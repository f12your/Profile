from flask import Flask, render_template, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# Thông tin cá nhân
profile_data = {
    "name": "Trần Thế Anh",
    "title": "Sinh viên Cơ Điện Tử",
    "university": "Đại học Bách Khoa",
    "email": "theanh.tran@email.com",
    "phone": "+84 123 456 789",
    "location": "Hồ Chí Minh, Việt Nam",
    "about": "Tôi là sinh viên năm 3 chuyên ngành Cơ Điện Tử với niềm đam mê về công nghệ, robotics và tự động hóa. Tôi luôn tìm hiểu và học hỏi những công nghệ mới để áp dụng vào thực tế.",
    "skills": [
        {"name": "Python", "level": 85},
        {"name": "C/C++", "level": 80},
        {"name": "Arduino", "level": 90},
        {"name": "AutoCAD", "level": 75},
        {"name": "SolidWorks", "level": 70},
        {"name": "PLC Programming", "level": 65},
        {"name": "HTML/CSS/JS", "level": 60},
        {"name": "Machine Learning", "level": 55}
    ],
    "projects": [
        {
            "title": "Hệ thống điều khiển tự động",
            "description": "Thiết kế và lập trình hệ thống điều khiển tự động cho dây chuyền sản xuất",
            "tech": ["Arduino", "C++", "Sensors"],
            "year": "2024"
        },
        {
            "title": "Robot di chuyển thông minh",
            "description": "Phát triển robot có khả năng tránh vật cản và định vị GPS",
            "tech": ["Python", "OpenCV", "Raspberry Pi"],
            "year": "2023"
        },
        {
            "title": "Website Portfolio",
            "description": "Thiết kế và phát triển website portfolio cá nhân với Flask",
            "tech": ["Python", "Flask", "HTML", "CSS", "JavaScript"],
            "year": "2024"
        }
    ],
    "education": [
        {
            "degree": "Cử nhân Cơ Điện Tử",
            "school": "Đại học Bách Khoa TP.HCM",
            "year": "2022 - 2026",
            "gpa": "3.5/4.0"
        }
    ],
    "interests": [
        "Robotics & Automation",
        "Internet of Things (IoT)",
        "Machine Learning",
        "3D Printing",
        "Electronics",
        "Programming",
        "Gaming",
        "Photography"
    ],
    "social": {
        "github": "https://github.com/theanh-tran",
        "linkedin": "https://linkedin.com/in/theanh-tran",
        "facebook": "https://facebook.com/theanh.tran"
    }
}

@app.route('/')
def index():
    return render_template('index.html', profile=profile_data)

@app.route('/api/profile')
def get_profile():
    return jsonify(profile_data)

@app.route('/api/current-time')
def get_current_time():
    return jsonify({
        'time': datetime.now().strftime('%H:%M:%S'),
        'date': datetime.now().strftime('%d/%m/%Y')
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
