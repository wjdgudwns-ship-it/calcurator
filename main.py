# d:\git-dir(khs) (2)\ksi_prj_revert_reset\main.py
import sys
from PyQt5 import QtWidgets
from ui import SumWidget

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SumWidget()
    window.show()
    sys.exit(app.exec_())
