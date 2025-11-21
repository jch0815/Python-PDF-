import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QFileDialog, QLabel, QWidget, QMessageBox,
                             QProgressBar)
from PyQt5.QtCore import Qt
from PyPDF2 import PdfReader, PdfWriter

class PDFWatermarkRemover(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF去水印工具")
        self.setGeometry(100, 100, 500, 300)
        
        self.initUI()
        self.input_file = ""
        
    def initUI(self):
        # 主窗口部件
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # 布局
        layout = QVBoxLayout()
        main_widget.setLayout(layout)
        
        # 标题
        title_label = QLabel("PDF去水印工具")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 20px;")
        layout.addWidget(title_label)
        
        # 文件选择区域
        file_layout = QHBoxLayout()
        
        self.file_label = QLabel("未选择文件")
        self.file_label.setStyleSheet("border: 1px solid #ccc; padding: 5px;")
        file_layout.addWidget(self.file_label, stretch=1)
        
        browse_btn = QPushButton("选择PDF")
        browse_btn.clicked.connect(self.browse_file)
        file_layout.addWidget(browse_btn)
        
        layout.addLayout(file_layout)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        # 操作按钮
        btn_layout = QHBoxLayout()
        
        remove_btn = QPushButton("去除水印")
        remove_btn.clicked.connect(self.remove_watermark)
        remove_btn.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        btn_layout.addWidget(remove_btn)
        
        layout.addLayout(btn_layout)
        
        # 底部信息
        info_label = QLabel("注意: 此工具适用于去除简单的文本/图像水印")
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("font-size: 12px; color: #666; margin-top: 20px;")
        layout.addWidget(info_label)
        
    def browse_file(self):
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getOpenFileName(
            self, "选择PDF文件", "", "PDF Files (*.pdf)", options=options)
        
        if file_name:
            self.input_file = file_name
            self.file_label.setText(os.path.basename(file_name))
    
    def remove_watermark(self):
        if not self.input_file:
            QMessageBox.warning(self, "警告", "请先选择PDF文件!")
            return
            
        output_file, _ = QFileDialog.getSaveFileName(
            self, "保存处理后的PDF", "", "PDF Files (*.pdf)")
            
        if not output_file:
            return
            
        try:
            self.progress_bar.setVisible(True)
            self.progress_bar.setValue(0)
            
            # 读取PDF文件
            reader = PdfReader(self.input_file)
            writer = PdfWriter()
            
            total_pages = len(reader.pages)
            
            for i, page in enumerate(reader.pages):
                # 这里是一个简单的去水印方法，实际效果取决于水印的类型
                # 对于更复杂的水印，可能需要更高级的处理方法
                
                # 移除页面上的所有注释（可能包含水印）
                if '/Annots' in page:
                    del page['/Annots']
                
                # 移除页面上的所有XObjects（可能包含水印图像）
                if '/XObject' in page['/Resources']:
                    del page['/Resources']['/XObject']
                
                writer.add_page(page)
                self.progress_bar.setValue(int((i + 1) / total_pages * 100))
                QApplication.processEvents()  # 更新UI
            
            # 保存处理后的PDF
            with open(output_file, "wb") as out_file:
                writer.write(out_file)
                
            self.progress_bar.setVisible(False)
            QMessageBox.information(self, "完成", "水印去除完成!")
            
        except Exception as e:
            self.progress_bar.setVisible(False)
            QMessageBox.critical(self, "错误", f"处理PDF时出错:\n{str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PDFWatermarkRemover()
    window.show()
    sys.exit(app.exec_())