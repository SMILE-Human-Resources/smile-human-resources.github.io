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
        ],
        "notes": [
            "Khai báo, lưu trữ và quản lý thông tin ứng viên.",
            "Theo dõi quá trình tuyển dụng và kết quả ứng viên.",
            "Lập kế hoạch tuyển dụng theo nhu cầu nhân sự."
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
        ],
        "notes": [
            "Quản lý thông tin cá nhân và hồ sơ nhân viên.",
            "Theo dõi thời gian thử việc và vị trí kiêm nhiệm.",
            "Quản lý nghiệp vụ điều chuyển nhân viên."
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
        ],
        "notes": [
            "Quản lý phép năm, ngày nghỉ và nghỉ bù.",
            "Tra cứu thông tin phục vụ quản lý nhân viên.",
            "Theo dõi thời hạn hợp đồng, visa và chứng chỉ.",
            "Quản lý kế hoạch và lịch đào tạo nhân viên."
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
            "Kiểm tra chấm công"
        ],
        "notes": [
            "Tiếp nhận dữ liệu giờ vào ra từ máy chấm công.",
            "Kiểm tra đi muộn, về sớm và thiếu lượt chấm công."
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
        ],
        "notes": [
            "Thiết lập lịch và ca làm việc cho nhân viên.",
            "Lập kế hoạch và điều chỉnh suất ăn nhân viên."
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
        ],
        "notes": [
            "Tổng hợp dữ liệu phục vụ tính ngày công.",
            "Xem kết quả tổng hợp công theo kỳ.",
            "Kiểm tra dữ liệu công của nhân viên theo từng ngày."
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
        ],
        "notes": [
            "Quản lý các khoản thu nhập và khấu trừ.",
            "Tính lương dựa trên bảng công và chế độ áp dụng.",
            "Xem kết quả tiền lương của nhân viên."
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
        ],
        "notes": [
            "Tổng hợp và tra cứu thông tin nhân sự.",
            "Theo dõi kết quả chấm công của nhân viên.",
            "Tổng hợp kết quả tiền lương."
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