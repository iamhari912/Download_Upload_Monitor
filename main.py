import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout,
    QPushButton, QSpinBox, QMessageBox
)
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QFont

from monitor import NetworkStats
from pdf_report import generate_pdf


class NetworkMonitor(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Network Monitoring Tool v1.0")
        self.setGeometry(300, 300, 500, 400)

        # Dark mode styling
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
            }
            QPushButton {
                background-color: #1f1f1f;
                padding: 8px;
                border-radius: 6px;
            }
            QSpinBox {
                background-color: #1f1f1f;
                padding: 5px;
            }
        """)

        layout = QVBoxLayout()

        font = QFont("Arial", 14)

        self.interface_label = QLabel("Active Interface: Detecting...")
        self.download_label = QLabel("Download: 0 Mbps")
        self.upload_label = QLabel("Upload: 0 Mbps")

        self.interface_label.setFont(font)
        self.download_label.setFont(font)
        self.upload_label.setFont(font)

        layout.addWidget(self.interface_label)
        layout.addWidget(self.download_label)
        layout.addWidget(self.upload_label)

        # Alert threshold
        self.threshold_box = QSpinBox()
        self.threshold_box.setRange(1, 1000)
        self.threshold_box.setValue(50)
        self.threshold_box.setPrefix("Alert Limit (Mbps): ")
        layout.addWidget(self.threshold_box)

        # Time range
        self.time_box = QSpinBox()
        self.time_box.setRange(10, 3600)
        self.time_box.setValue(60)
        self.time_box.setPrefix("Graph Duration (sec): ")
        layout.addWidget(self.time_box)

        # PDF button
        self.pdf_button = QPushButton("Generate PDF Report")
        self.pdf_button.clicked.connect(self.create_pdf)
        layout.addWidget(self.pdf_button)

        self.setLayout(layout)

        # Network logic
        self.network = NetworkStats()

        # History storage
        self.history_download = []
        self.history_upload = []

        # Set interface
        interface = self.network.get_active_interface()
        self.interface_label.setText(f"Active Interface: {interface}")

        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_speed)
        self.timer.start(1000)

    def update_speed(self):
        download, upload = self.network.get_speed()

        self.download_label.setText(f"Download: {download:.2f} Mbps")
        self.upload_label.setText(f"Upload: {upload:.2f} Mbps")

        self.history_download.append(download)
        self.history_upload.append(upload)

        # Maintain selected time window
        max_time = self.time_box.value()
        if len(self.history_download) > max_time:
            self.history_download.pop(0)
            self.history_upload.pop(0)

        # Alert system
        if download > self.threshold_box.value():
            QMessageBox.warning(
                self,
                "Bandwidth Alert",
                f"Download exceeded {self.threshold_box.value()} Mbps!"
            )

    def create_pdf(self):
        pdf_file = generate_pdf(self.history_download, self.history_upload)

        if pdf_file:
            QMessageBox.information(
                self,
                "Success",
                f"PDF Report Generated:\n{pdf_file}"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NetworkMonitor()
    window.show()
    sys.exit(app.exec())