import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel

class VisionControlPanel(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Set up the main window
        self.setWindowTitle("Vision Arm Control Panel")
        self.resize(400, 300)

        # 1. Create the widgets (the visual elements)
        self.status_label = QLabel("Status: System Standby")
        self.status_label.setAlignment(Qt.AlignCenter)
        
        self.btn_init_camera = QPushButton("Initialize Camera Feed")
        self.btn_home_arm = QPushButton("Move Arm to Home Position")

        # 2. Create a layout and add the widgets
        layout = QVBoxLayout()
        layout.addWidget(self.status_label)
        layout.addWidget(self.btn_init_camera)
        layout.addWidget(self.btn_home_arm)

        # 3. Create a central container and apply the layout
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # 4. Connect the buttons to actual functions (Signals and Slots)
        self.btn_init_camera.clicked.connect(self.start_camera)
        self.btn_home_arm.clicked.connect(self.home_arm)

    # These functions run when the buttons are clicked
    def start_camera(self):
        self.status_label.setText("Status: Camera Active")
        print("Connecting to CV feed...")

    def home_arm(self):
        self.status_label.setText("Status: Moving to [0, 0, 0]")
        print("Sending home command via ROS...")

# The standard boilerplate to run a Qt app
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VisionControlPanel()
    window.show()
    sys.exit(app.exec())