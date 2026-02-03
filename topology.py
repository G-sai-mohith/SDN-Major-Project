from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.cli import CLI
from mininet.log import setLogLevel

class SdnTopo(Topo):
    def build(self):
        # Add a central switch
        s1 = self.addSwitch('s1')

        # Add Hosts
        h1 = self.addHost('h1', ip='10.0.0.1', mac='00:00:00:00:00:01') # Normal User
        h2 = self.addHost('h2', ip='10.0.0.2', mac='00:00:00:00:00:02') # Normal User
        h3 = self.addHost('h3', ip='10.0.0.3', mac='00:00:00:00:00:03') # Attacker

        # Connect them to the switch
        self.addLink(h1, s1)
        self.addLink(h2, s1)
        self.addLink(h3, s1)

def run():
    # Create the network using our custom topology
    topo = SdnTopo()
    net = Mininet(topo=topo, controller=RemoteController)

    # Start the network
    net.start()
    print("------------------------------------------------")
    print("   NETWORK STARTED: h1, h2 (Normal), h3 (Attacker)")
    print("------------------------------------------------")

    # Open the command line for the user to run pings/attacks
    CLI(net)

    # Stop after user exits
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()
