# d:\git-dir(khs) (2)\ksi_prj_revert_reset\ui.py
from PyQt5 import QtWidgets
from PyQt5 import QtWidgets, QtGui

class SumWidget(QtWidgets.QWidget):
    """두 숫자를 더하는 UI와 로직을 담당하는 위젯"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        self._connect_signals()

    def _setup_ui(self):
        """위젯들을 생성하고 레이아웃을 설정합니다."""
        self.setWindowTitle("덧셈 프로그램")

        # 레이아웃과 위젯 생성
        layout = QtWidgets.QVBoxLayout()
        self.edit_a = QtWidgets.QLineEdit()
        self.edit_a.setPlaceholderText("첫 번째 숫자를 입력하세요")
        # 숫자만 입력 가능하도록 Validator 설정
        self.edit_a.setValidator(QtGui.QDoubleValidator())

        self.edit_b = QtWidgets.QLineEdit()
        self.edit_b.setPlaceholderText("두 번째 숫자를 입력하세요")
        # 숫자만 입력 가능하도록 Validator 설정
        self.edit_b.setValidator(QtGui.QDoubleValidator())

        self.add_btn = QtWidgets.QPushButton("add")
        self.result_label = QtWidgets.QLabel("result: ")

        # 레이아웃에 위젯 추가
        layout.addWidget(self.edit_a)
        layout.addWidget(self.edit_b)
        layout.addWidget(self.add_btn)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def _connect_signals(self):
        """위젯의 시그널(예: 버튼 클릭)을 슬롯(예: 실행될 함수)에 연결합니다."""
        self.add_btn.clicked.connect(self._on_add_clicked)
        # Enter 키를 눌렀을 때도 덧셈이 실행되도록 연결
        self.edit_a.returnPressed.connect(self._on_add_clicked)
        self.edit_b.returnPressed.connect(self._on_add_clicked)

    def _parse_number(self, text: str) -> float:
        """문자열을 파싱하여 숫자로 변환합니다. 비어있으면 ValueError를 발생시킵니다."""
        if not text:
            raise ValueError("입력값이 비어있습니다.")
        return float(text)

    def _on_add_clicked(self):
        """'더하기' 버튼이 클릭되었을 때 실행될 함수"""
        text_a = self.edit_a.text()
        text_b = self.edit_b.text()

        # 입력값이 비어있는지 확인
        if not text_a or not text_b:
            self.result_label.setText("오류: 모든 값을 입력하세요.")
            return

        try:
            num_a = self._parse_number(self.edit_a.text())
            num_b = self._parse_number(self.edit_b.text())
            # QDoubleValidator가 올바른 형식의 입력을 보장하지만,
            # 만약을 대비해 float 변환은 try-except 내에서 수행합니다.
            num_a = float(text_a)
            num_b = float(text_b)
            result = num_a + num_b

            # 결과가 정수이면 정수 형태로 표시
            if result.is_integer():
                self.result_label.setText(f"result: {int(result)}")
            else:
                self.result_label.setText(f"result: {result}")
            # f-string의 'g' 포맷을 사용하여 소수점 아래가 0이면 정수처럼 표시
            self.result_label.setText(f"result: {result:g}")

        except ValueError:
            # 이 경우는 거의 발생하지 않지만, 안정성을 위해 유지합니다.
            self.result_label.setText("오류: 유효한 숫자를 입력하세요.")
