# port_monitor_controller.py
from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet, ethernet
import datetime
import json

LOG_FILE = "port_events.log"

class PortMonitorController(app_manager.RyuApp):
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.mac_to_port = {}
        self.port_status = {}   # stores current status of each port
        self.logger.info("Port Monitor Controller started")

    def log_event(self, msg):
        """Write event to log file with timestamp"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] {msg}"
        print(entry)
        with open(LOG_FILE, "a") as f:
            f.write(entry + "\n")

    @set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
    def switch_features_handler(self, ev):
        """Install default table-miss flow entry"""
        datapath = ev.msg.datapath
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        match = parser.OFPMatch()
        actions = [parser.OFPActionOutput(ofproto.OFPP_CONTROLLER,
                                          ofproto.OFPCML_NO_BUFFER)]
        self.add_flow(datapath, 0, match, actions)
        self.log_event(f"Switch {datapath.id} connected")

    def add_flow(self, datapath, priority, match, actions):
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS, actions)]
        mod = parser.OFPFlowMod(datapath=datapath, priority=priority,
                                match=match, instructions=inst)
        datapath.send_msg(mod)

    @set_ev_cls(ofp_event.EventOFPPortStatus, MAIN_DISPATCHER)
    def port_status_handler(self, ev):
        """CORE: Detect port UP/DOWN events"""
        msg = ev.msg
        dp = msg.datapath
        ofproto = dp.ofproto
        port = msg.desc
        port_no = port.port_no
        port_name = port.name.decode('utf-8')

        reason_map = {
            ofproto.OFPPR_ADD: "ADDED",
            ofproto.OFPPR_DELETE: "DELETED",
            ofproto.OFPPR_MODIFY: "MODIFIED"
        }
        reason = reason_map.get(msg.reason, "UNKNOWN")

        # Determine link state
        link_down = bool(port.state & ofproto.OFPPS_LINK_DOWN)
        status = "DOWN" if link_down else "UP"

        prev = self.port_status.get((dp.id, port_no))
        self.port_status[(dp.id, port_no)] = status

        alert = ""
        if prev and prev != status:
            alert = f"  *** ALERT: Port state changed {prev} -> {status} ***"

        self.log_event(
            f"Switch {dp.id} | Port {port_no} ({port_name}) | "
            f"Reason: {reason} | State: {status}{alert}"
        )

    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def packet_in_handler(self, ev):
        """Learning switch logic"""
        msg = ev.msg
        dp = msg.datapath
        ofproto = dp.ofproto
        parser = dp.ofproto_parser
        in_port = msg.match['in_port']

        pkt = packet.Packet(msg.data)
        eth = pkt.get_protocols(ethernet.ethernet)[0]
        dst = eth.dst
        src = eth.src
        dpid = dp.id

        self.mac_to_port.setdefault(dpid, {})
        self.mac_to_port[dpid][src] = in_port

        out_port = self.mac_to_port[dpid].get(dst, ofproto.OFPP_FLOOD)
        actions = [parser.OFPActionOutput(out_port)]

        if out_port != ofproto.OFPP_FLOOD:
            match = parser.OFPMatch(in_port=in_port, eth_dst=dst)
            self.add_flow(dp, 1, match, actions)

        out = parser.OFPPacketOut(
            datapath=dp, buffer_id=msg.buffer_id,
            in_port=in_port, actions=actions, data=msg.data
        )
        dp.send_msg(out)
