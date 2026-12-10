"""Giữ từ ghép tiếng Việt không bị tách dòng: nối các âm tiết bằng dấu cách không ngắt (U+00A0).

Chỉ đụng vào phần chữ hiển thị trong site/index.html (bỏ qua thẻ, thuộc tính, script, style, title).
Chạy lại an toàn nhiều lần. Thêm từ mới vào WORDS khi sửa nội dung.
"""
import re, sys
from pathlib import Path

NB = " "
WORDS = """
cá nhân hoá|thời gian thực|người quản lý|giá trị gia tăng|thông báo đơn hàng
OM Nướng|MISA CukCuk|Nghĩa Nhân|Hồ Quốc Văn|Hoàng Văn Thụ|Thủ Đức|Flavors Vietnam|Việt Nam|TP.HCM
phần mềm|hoá đơn|kế toán|hệ quả|kiểm soát|xuyên suốt|nhà hàng|ẩm thực|chi nhánh|quản trị|quản lý|tập trung
đội ngũ|lắng nghe|nền tảng|câu chuyện|mở đầu|mở rộng|lựa chọn|an tâm|đồng hành|bền vững|chia sẻ|mục lục
giá trị|niềm tin|thước phim|phát triển|bán hàng|kết nối|gắn bó|đo đếm|chủ động|cập nhật|chính sách|hỗ trợ
kịp thời|trợ giúp|lượt khách|cao điểm|gia hạn|thương hiệu|hành trình|bếp than|thuần Việt|gợi nhớ|làng quê
rợp mát|bàn ghế|chén dĩa|đất nung|trải nghiệm|tự tay|thân mật|vui vẻ|danh hiệu|tinh thần|tiên phong|giải pháp
vận hành|gọi món|điện tử|tự động|báo cáo|doanh thu|quán ăn|cà phê|mô hình|tin dùng|quốc gia|bài toán|cửa hàng
không gian|đèn dây|đặc trưng|khởi đầu|từng bước|định hình|phong cách|phục vụ|gia đình|nhân viên|văn phòng
gặp gỡ|chú trọng|chất lượng|nguyên liệu|khách hàng|chuẩn bị|quy mô|áp lực|điều hành|thời điểm|hệ thống
dữ liệu|đơn hàng|liên tục|phát sinh|bức tranh|tổng thể|tổng hợp|thông tin|rời rạc|hoạt hoạ|minh hoạ|đầu mối
sử dụng|đơn vị|tuy nhiên|tổ chức|trước đây|đáp ứng|nhu cầu|theo dõi|tìm kiếm|công cụ|ghi nhận|kinh doanh
hoạt động|cơ duyên|bộ phận|liên hệ|tổng đài|hiện hữu|tư vấn|ưu điểm|nổi bật|khả năng|tình hình|thuận tiện
điểm bán|tính năng|thông báo|thiết bị|góp phần|thao tác|tiếp nhận|nhanh chóng|đặc biệt|đánh giá|nghiệp vụ
phối hợp|đối soát|chứng từ|thay thế|ổn định|quan hệ|chấm công|xuất phát|song song|trao đổi|lĩnh vực|áp dụng
hàng hoá|dịch vụ|ảnh hưởng|trực tiếp|công tác|quy định|thay đổi|doanh nghiệp|nắm bắt|hạn chế|sai sót|chi phí
khắc phục|rủi ro|thực hiện|nghĩa vụ|tình huống|rà soát|phân biệt|thuế suất|gia tăng|mặt hàng|đồ uống
hướng dẫn|kiểm tra|xử lý|nhận diện|nguy cơ|ướp sả|lẩu tôm|trà sen|đáng quý|giải thích|góc nhìn|tìm hiểu
thông tư|nghị định|quy trình|hằng ngày|lợi thế|đồng thời|rõ ràng|gánh nặng|kỹ thuật|giới hạn|hành chính
trân trọng|sẵn sàng|quá trình|phản hồi|điều chỉnh|né tránh|sản phẩm|phương án|tận tâm|đại diện|dự án|góp ý
thực tế|tiếp tục|nâng cấp|hạ tầng|đầu tư|khoảnh khắc|làm việc|kết quả|chiến lược|nỗ lực|công nghệ|chuẩn hoá
đối tác|hiệu quả|bạn bè|liên kết|sao chép|khám phá|lẩu nướng|sự kiện|món ăn|thăn bò|tổng đài|quầy vận hành
chiến dịch|mã QR|một số|tạo nên|vai trò|trước hết|mức thuế|nhóm hàng|lần gia hạn|đêm muộn|tối muộn|cơ sở|quy mô|công tác|đồng hành|điều khiến|trong hai năm|sau hai năm
""".replace("\n", "|").split("|")
WORDS = sorted({w.strip() for w in WORDS if w.strip()}, key=len, reverse=True)
L = r"(?<![\w])"
R = r"(?![\w])"
PATS = [re.compile(L + r"\s+".join(map(re.escape, w.split())) + R, re.I) for w in WORDS]


def fix_text(t: str) -> str:
    for p in PATS:
        t = p.sub(lambda m: re.sub(r"\s+", NB, m.group(0)), t)
    # số + đơn vị đi liền (10 chi nhánh, 2 năm, 1.000 lượt), dấu gạch dài không đứng đầu dòng
    t = re.sub(r"(?<![\w.])(\d[\d.,%+]*) (?=[\wÀ-ỹ])", r"\1" + NB, t)
    t = re.sub(r" ([—–·])", NB + r"\1", t)
    return t


def main(path: Path):
    s = path.read_text()
    parts = re.split(r"(<[^>]+>)", s)
    skip = None
    out = []
    for p in parts:
        if p.startswith("<"):
            m = re.match(r"<\s*(/)?\s*(script|style|title)\b", p, re.I)
            if m:
                skip = None if m.group(1) else m.group(2).lower()
            out.append(p)
        elif skip or "<body" not in "".join(out):
            out.append(p)
        else:
            out.append(fix_text(p))
    new = "".join(out)
    path.write_text(new)
    print("nbsp:", new.count(NB))


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "site/index.html"))
