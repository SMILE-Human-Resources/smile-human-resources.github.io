
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"
TEMPLATE_DIR = BASE_DIR / "templates"

MODULES = [
    {
        "id": "recruitment",
        "number": "01",
        "name": "Recruitment",
        "description": "Tuyển dụng",
        "color": "#2563EB",
        "functions": [
            "Hồ sơ ứng viên",
            "Quản lý tuyển dụng",
            "Kế hoạch tuyển dụng"
        ]
    },
    {
        "id": "profile",
        "number": "02",
        "name": "Profile",
        "description": "Hồ sơ nhân sự",
        "color": "#0891B2",
        "functions": [
            "Hồ sơ nhân viên",
            "Thử việc và kiêm nhiệm",
            "Điều chuyển nhân sự"
        ]
    },
    {
        "id": "employees",
        "number": "03",
        "name": "Employees",
        "description": "Quản lý nhân viên",
        "color": "#059669",
        "functions": [
            "Quỹ ngày và chế độ",
            "Thông tin nhân viên",
            "Theo dõi thời hạn",
            "Quản lý đào tạo"
        ]
    },
    {
        "id": "timekeeping",
        "number": "04",
        "name": "TimeKeeping",
        "description": "Giờ vào ra",
        "color": "#DC2626",
        "functions": [
            "Lấy dữ liệu",
            "Kiểm tra chấm công",
            "Điều chỉnh dữ liệu"
        ]
    },
    {
        "id": "roster",
        "number": "05",
        "name": "Roster",
        "description": "Phân ca",
        "color": "#D97706",
        "functions": [
            "Phân ca làm việc",
            "Quản lý suất ăn"
        ]
    },
    {
        "id": "attendance",
        "number": "06",
        "name": "Attendance Record",
        "description": "Tổng hợp bảng công",
        "color": "#0D9488",
        "functions": [
            "Tính công",
            "Bảng công tổng hợp",
            "Bảng công chi tiết"
        ]
    },
    {
        "id": "salary",
        "number": "07",
        "name": "Salary",
        "description": "Tiền lương",
        "color": "#4F46E5",
        "functions": [
            "Thu nhập và khấu trừ",
            "Tính lương",
            "Phiếu lương"
        ]
    },
    {
        "id": "reports",
        "number": "09",
        "name": "Reports",
        "description": "Báo cáo",
        "color": "#64748B",
        "functions": [
            "Báo cáo nhân sự",
            "Báo cáo chấm công",
            "Báo cáo tiền lương"
        ]
    }
]


def build_website():
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=True
    )

    template = env.get_template("index.html")

    html = template.render(
        modules=MODULES,
        module_count=len(MODULES)
    )

    output = DOCS_DIR / "index.html"
    output.write_text(html, encoding="utf-8")

    print("================================")
    print("SMILE HR TRAINING")
    print("Build website successfully!")
    print(f"Output: {output}")
    print("================================")


if __name__ == "__main__":
    build_website()
