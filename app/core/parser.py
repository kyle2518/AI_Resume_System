import streamlit as st
import io
import pdfplumber
import docx
from PIL import Image

class ResumeParser:
    """简历文件解析器"""
    
    @classmethod
    def extract_text(cls, file) -> str:
        """主入口：根据文件类型调用不同的解析方法"""
        file_type = file.name.split(".")[-1].lower()
        
        if file_type == "pdf":
            return cls._extract_from_pdf(file)
        elif file_type == "docx":
            return cls._extract_from_docx(file)
        elif file_type in ['jpg', 'jpeg', 'png']:
            return cls._extract_from_image(file)
        else:
            raise ValueError(f"不支持的文件格式: {file_type}")

    @classmethod
    def _extract_from_pdf(cls, file) -> str:
        """解析 PDF 文件"""
        text = ""
        try:
            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            st.error(f"PDF 解析失败: {str(e)}")
        return text

    @classmethod
    def _extract_from_docx(cls, file) -> str:
        """解析 DOCX 文件"""
        text = []
        try:
            doc = docx.Document(file)
            for paragraph in doc.paragraphs:
                text.append(paragraph.text)
        except Exception as e:
            st.error(f"DOCX 解析失败: {str(e)}")
        return "\n".join(text)

    @classmethod
    def _extract_from_image(cls, file) -> str:
        """解析图片文件（OCR）"""
        try:
            import easyocr
            
            # 读取图片
            image = Image.open(file)
            
            # 转换为字节数组以供 EasyOCR 使用
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format=image.format if image.format else 'PNG')
            img_byte_arr = img_byte_arr.getvalue()
            
            # 创建 OCR 读取器（支持中英文）
            with st.spinner('正在使用 EasyOCR 识别图片文字...'):
                reader = easyocr.Reader(['ch_sim', 'en'], gpu=False, verbose=False)
                results = reader.readtext(img_byte_arr)
            
            # 提取所有识别的文本
            text = "\n".join([result[1] for result in results])
            return text
            
        except ImportError:
            st.error("请安装 easyocr: pip install easyocr")
            return ""
        except Exception as e:
            st.error(f"图片识别失败: {str(e)}")
            return ""
    
    @classmethod
    def get_file_info(cls, file) -> dict:
        """获取文件基本信息"""
        return {
            "name": file.name,
            "size_kb": f"{file.size / 1024:.2f}",
            "type": file.name.split(".")[-1].lower()
        }
