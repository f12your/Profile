# Portfolio Website - Trần Thế Anh

Một trang portfolio cá nhân siêu đẹp và sinh động được xây dựng bằng Python Flask với giao diện hiện đại và responsive.

## ✨ Tính năng

- **Giao diện hiện đại**: Thiết kế responsive với CSS3 và animations mượt mà
- **Hiệu ứng động**: JavaScript tạo ra các hiệu ứng tương tác sinh động
- **Responsive Design**: Tối ưu cho mọi thiết bị từ desktop đến mobile
- **Loading Screen**: Màn hình loading với animation đẹp mắt
- **Smooth Scrolling**: Cuộn mượt mà giữa các section
- **Interactive Elements**: Các phần tử tương tác với hover effects
- **Contact Form**: Form liên hệ với validation
- **Real-time Effects**: Hiệu ứng thời gian thực và parallax

## 🚀 Cài đặt và chạy

### Yêu cầu hệ thống
- Python 3.7+
- pip (Python package manager)

### Cài đặt

1. **Clone repository hoặc tải về**
```bash
git clone <repository-url>
cd Profile
```

2. **Cài đặt dependencies**
```bash
pip install -r requirements.txt
```

3. **Chạy ứng dụng**
```bash
python app.py
```

4. **Truy cập website**
Mở trình duyệt và truy cập: `http://localhost:5000`

## 📁 Cấu trúc thư mục

```
Profile/
├── app.py                 # Flask application chính
├── requirements.txt       # Python dependencies
├── README.md             # Hướng dẫn sử dụng
├── templates/
│   └── index.html        # HTML template chính
└── static/
    ├── css/
    │   └── style.css     # CSS styles
    ├── js/
    │   └── script.js     # JavaScript functionality
    └── images/           # Thư mục chứa hình ảnh
```

## 🎨 Các section chính

### 1. Hero Section
- Giới thiệu cá nhân với animation typing effect
- Profile card với social links
- Call-to-action buttons
- Floating shapes với parallax effect

### 2. About Section
- Thông tin giới thiệu chi tiết
- Statistics counter animation
- Tech icons với floating animation

### 3. Skills Section
- Progress bars với animation
- Responsive grid layout
- Hover effects

### 4. Projects Section
- Project cards với overlay effects
- Technology tags
- Responsive grid

### 5. Contact Section
- Contact information
- Contact form với validation
- Social media links

## 🛠️ Tùy chỉnh

### Thay đổi thông tin cá nhân
Chỉnh sửa file `app.py` trong phần `profile_data`:

```python
profile_data = {
    "name": "Tên của bạn",
    "title": "Chức danh",
    "email": "email@example.com",
    # ... các thông tin khác
}
```

### Thay đổi màu sắc
Chỉnh sửa file `static/css/style.css`:

```css
/* Gradient chính */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Màu accent */
color: #667eea;
```

### Thêm dự án mới
Thêm vào mảng `projects` trong `profile_data`:

```python
{
    "title": "Tên dự án",
    "description": "Mô tả dự án",
    "tech": ["Python", "Flask", "CSS"],
    "year": "2024"
}
```

## 📱 Responsive Design

Website được tối ưu cho:
- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: < 768px

## 🎯 Hiệu ứng đặc biệt

- **Loading Animation**: Gear spinning animation
- **Typing Effect**: Tên hiển thị với hiệu ứng gõ
- **Parallax Scrolling**: Floating shapes di chuyển theo scroll
- **Counter Animation**: Số liệu thống kê tăng dần
- **Progress Bars**: Thanh kỹ năng fill dần
- **Hover Effects**: Hiệu ứng khi hover
- **Ripple Effect**: Hiệu ứng sóng khi click button
- **Particle System**: Hệ thống hạt nhỏ bay lơ lửng

## 🔧 Công nghệ sử dụng

### Backend
- **Python Flask**: Web framework
- **Jinja2**: Template engine

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling với Flexbox/Grid
- **JavaScript (ES6+)**: Interactive functionality
- **Font Awesome**: Icons
- **Google Fonts**: Typography (Poppins)

### Features
- **Responsive Design**: Mobile-first approach
- **CSS Animations**: Smooth transitions
- **Intersection Observer**: Scroll-triggered animations
- **Form Validation**: Client-side validation
- **Progressive Enhancement**: Works without JavaScript

## 📞 Liên hệ

- **Email**: theanh.tran@email.com
- **Phone**: +84 123 456 789
- **Location**: Hồ Chí Minh, Việt Nam

## 📄 License

Dự án này được tạo ra cho mục đích học tập và portfolio cá nhân.

---

**Tạo bởi**: Trần Thế Anh - Sinh viên Cơ Điện Tử
**Năm**: 2024
