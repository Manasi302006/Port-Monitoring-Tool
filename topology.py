# topology.py
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.cli import CLI
from mininet.log import setLogLevel
from mininet.link import TCLink

def run():
    setLogLevel('info')
    net = Mininet(controller=RemoteController, link=TCLink)

    # Add controller (Ryu running separately)
    c0 = net.addController('c0', ip='127.0.0.1', port=6633)

    # Add switch
    s1 = net.addSwitch('s1')

    # Add hosts
    h1 = net.addHost('h1', ip='10.0.0.1')
    h2 = net.addHost('h2', ip='10.0.0.2')
    h3 = net.addHost('h3', ip='10.0.0.3')

    # Add links
    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(h3, s1)

    net.start()
    CLI(net)
    net.stop()

if __name__ == '__main__':
    run()
