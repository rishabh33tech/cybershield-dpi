from datetime import datetime

from core.dpi_engine import DPIEngine
from core.detector import ThreatDetector
from core.logger import PacketLogger

from database.models import insert_packet


class PacketAnalyzer:

    @staticmethod
    def process(packet):

        packet_info = DPIEngine.inspect(packet)

        threat = ThreatDetector.detect(packet_info)

        PacketLogger.log(packet_info, threat)

        insert_packet(
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            packet_info["src_ip"],
            packet_info["dst_ip"],
            str(packet_info["protocol"]),
            packet_info["length"],
            threat
        )