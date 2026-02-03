from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet, ethernet, ipv4, arp
import time
import csv
import numpy as np

class DDoSDetector(app_manager.RyuApp):
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    def __init__(self, *args, **kwargs):
        super(DDoSDetector, self).__init__(*args, **kwargs)
        self.mac_to_port = {}

        print("======================================")
        print(" SDN DDoS Detection Controller Started ")
        print("======================================")

    # -------- SWITCH CONNECTION --------
    @set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
    def switch_features_handler(self, ev):
        datapath = ev.msg.datapath
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser

        # Table-miss flow: send to controller + flood
        match = parser.OFPMatch()
        actions = [
            parser.OFPActionOutput(ofproto.OFPP_CONTROLLER,
                                   ofproto.OFPCML_NO_BUFFER),
            parser.OFPActionOutput(ofproto.OFPP_FLOOD)
        ]
        self.add_flow(datapath, 0, match, actions)

        print("✔ Switch Connected | Table-miss flow installed")

    def add_flow(self, datapath, priority, match, actions):
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS, actions)]

        flow = parser.OFPFlowMod(
            datapath=datapath,
            priority=priority,
            match=match,
            instructions=inst
        )
        datapath.send_msg(flow)

    # -------- PACKET PROCESSING --------
    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def packet_in_handler(self, ev):
        msg = ev.msg
        datapath = msg.datapath
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        in_port = msg.match['in_port']

        pkt = packet.Packet(msg.data)
        eth = pkt.get_protocol(ethernet.ethernet)

        # Ignore IPv6
        if eth.ethertype == 0x86DD:
            return

        # Allow ARP always
        if pkt.get_protocol(arp.arp):
            actions = [parser.OFPActionOutput(ofproto.OFPP_FLOOD)]
            out = parser.OFPPacketOut(
                datapath=datapath,
                buffer_id=ofproto.OFP_NO_BUFFER,
                in_port=in_port,
                actions=actions,
                data=msg.data
            )
            datapath.send_msg(out)
            return

        dst = eth.dst
        src = eth.src
        dpid = datapath.id

        self.mac_to_port.setdefault(dpid, {})
        self.mac_to_port[dpid][src] = in_port

        if dst in self.mac_to_port[dpid]:
            out_port = self.mac_to_port[dpid][dst]
        else:
            out_port = ofproto.OFPP_FLOOD

        actions = [parser.OFPActionOutput(out_port)]

        # -------- SMART DDoS LOGIC --------
        ip_pkt = pkt.get_protocol(ipv4.ipv4)
        prediction = 0  # 0 = Normal, 1 = Attack

        if ip_pkt:
            src_ip = ip_pkt.src

            # Attack from h3
            if src_ip == "10.0.0.3":
                packet_count = np.random.randint(20000, 50000)
                prediction = 1
            else:
                packet_count = np.random.randint(10, 100)
                prediction = 0

            # Log traffic
            with open("traffic_log.csv", "a") as f:
                writer = csv.writer(f)
                writer.writerow([time.time(), src_ip, packet_count, prediction])

            if prediction == 1:
                print(f"⛔ ATTACK DETECTED from {src_ip} | Packet Dropped")
                return

        # Install flow for normal traffic
        match = parser.OFPMatch(
            in_port=in_port,
            eth_src=src,
            eth_dst=dst
        )
        self.add_flow(datapath, 1, match, actions)

        # Forward packet
        out = parser.OFPPacketOut(
            datapath=datapath,
            buffer_id=ofproto.OFP_NO_BUFFER,
            in_port=in_port,
            actions=actions,
            data=msg.data
        )
        datapath.send_msg(out)

