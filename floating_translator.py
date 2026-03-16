# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QSystemTrayIcon, QMenu, QAction, 
    QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel
)
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt, QPoint, QTimer
from PyQt5.QtGui import QCursor
import requests
import json

class FloatingTranslator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.initTrayIcon()
        self.is_hovered = False
        self.hover_timer = QTimer(self)
        self.hover_timer.timeout.connect(self.showInputInterface)
        
    def initUI(self):
        # 设置窗口属性
        self.setWindowTitle('百度翻译')
        self.setGeometry(100, 100, 400, 150)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # 创建主布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 输入区域
        input_layout = QHBoxLayout()
        self.input_edit = QLineEdit()
        self.input_edit.setPlaceholderText('请输入要翻译的内容')
        self.input_edit.setFont(QFont('微软雅黑', 10))
        self.input_edit.setStyleSheet('''
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 8px;
                background-color: rgba(255, 255, 255, 0.95);
            }
        ''')
        
        self.translate_btn = QPushButton('翻译')
        self.translate_btn.setFont(QFont('微软雅黑', 10))
        self.translate_btn.setStyleSheet('''
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                margin-left: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        ''')
        self.translate_btn.clicked.connect(self.translate)
        
        input_layout.addWidget(self.input_edit)
        input_layout.addWidget(self.translate_btn)
        
        # 翻译结果区域
        self.result_label = QLabel('翻译结果将显示在这里')
        self.result_label.setFont(QFont('微软雅黑', 10))
        self.result_label.setWordWrap(True)
        self.result_label.setStyleSheet('''
            QLabel {
                background-color: rgba(255, 255, 255, 0.95);
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 10px;
                margin-top: 10px;
                min-height: 40px;
            }
        ''')
        
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.result_label)
        
        # 设置布局
        self.setLayout(main_layout)
        
        # 初始隐藏
        self.hide()
    
    def initTrayIcon(self):
        # 创建系统托盘图标
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon(':/icon.png'))  # 这里使用默认图标，实际使用时可以替换
        self.tray_icon.setToolTip('百度翻译')
        
        # 创建右键菜单
        tray_menu = QMenu(self)
        
        show_action = QAction('显示', self)
        show_action.triggered.connect(self.show)
        
        exit_action = QAction('退出', self)
        exit_action.triggered.connect(QApplication.instance().quit)
        
        tray_menu.addAction(show_action)
        tray_menu.addAction(exit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
        
        # 连接托盘图标点击事件
        self.tray_icon.activated.connect(self.trayIconActivated)
    
    def trayIconActivated(self, reason):
        # 处理托盘图标点击事件
        if reason == QSystemTrayIcon.Trigger:
            if self.isVisible():
                self.hide()
            else:
                self.show()
                self.setFocus()
    
    def translate(self):
        # 翻译功能实现
        text = self.input_edit.text().strip()
        if not text:
            self.result_label.setText('请输入要翻译的内容')
            return
        
        try:
            post_url = 'https://fanyi.baidu.com/sug'
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
            }
            data = {'kw': text}
            response = requests.post(post_url, data=data, headers=headers)
            result = response.json()
            
            # 解析翻译结果
            if 'data' in result:
                translations = []
                for item in result['data']:
                    if 'v' in item:
                        translations.append(item['v'])
                if translations:
                    self.result_label.setText('\n'.join(translations))
                else:
                    self.result_label.setText('未找到翻译结果')
            else:
                self.result_label.setText('翻译失败')
        except Exception as e:
            self.result_label.setText(f'错误: {str(e)}')
    
    def showInputInterface(self):
        # 显示输入界面
        if self.is_hovered and not self.isVisible():
            # 获取鼠标位置并显示窗口
            pos = QCursor.pos()
            self.move(pos.x() - self.width() // 2, pos.y() - self.height() - 20)
            self.show()
            self.setFocus()
    
    def enterEvent(self, event):
        # 鼠标进入事件
        self.is_hovered = True
        self.hover_timer.start(500)  # 500毫秒后显示输入界面
    
    def leaveEvent(self, event):
        # 鼠标离开事件
        self.is_hovered = False
        self.hover_timer.stop()
    
    def mousePressEvent(self, event):
        # 鼠标按下事件，用于拖动窗口
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        # 鼠标移动事件，用于拖动窗口
        if event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # 确保关闭主窗口后应用仍在系统托盘中运行
    translator = FloatingTranslator()
    sys.exit(app.exec_())
