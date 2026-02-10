from PIL import Image

def create_resume_image():
    """创建一个简单的简历图片用于测试"""
    img = Image.new('RGB', (800, 1000), color='white')
    
    # 注意：这只是创建一个空白图片
    # 在实际使用中，您应该上传真实的简历扫描件或照片
    
    img.save('sample_resume.png')
    print("示例简历图片已创建: sample_resume.png")
    print("注意：这是一个空白图片，请使用真实的简历图片进行测试")

if __name__ == "__main__":
    create_resume_image()
