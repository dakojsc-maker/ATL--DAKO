"""
DAKO — Giải pháp đào tạo an toàn tổng thể cho doanh nghiệp cảng (5 loại cảng).
Writes content.json for build_cang.py (template M08, port variant: lib/layouts_port.py).

    python decks/dako-cang/make_content.py
    python build_cang.py --content decks/dako-cang/content.json --out decks/dako-cang --name DAKO-Dao-tao-an-toan-cang

Legal bases checked in 11/2026 (NĐ 44/2016 sđ NĐ 140/2018, 04/2023; Luật PCCC & CNCH 2024 + NĐ 105/2025; TT 19/2016/TT-BYT;
Luật Hóa chất 2025 + NĐ 25/2026; TT 27/2011 sđ TT 03/2024; TT 64/2024/TT-BGTVT). Re-check before quoting a contract.
Courses marked ★ have DAKO's own frame duration (adjusted after the site survey); ◆ = with a licensed partner.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
D = 'assets/images/src/dako/'

PHOTOS = {
    'logo': D + 'logo_dako.png',
    'gpdkkd': D + 'gpdkkd.jpg', 'xn1': D + 'xacnhan_nganhnghe_1.jpg', 'xn2': D + 'xacnhan_nganhnghe_2.jpg',
    'gcn_bia': D + 'gcn_bia.jpg', 'gcn_trong': D + 'gcn_trong.jpg', 'the_n3': D + 'the_atld_cang.png',
    # real port photos (Open Images, CC BY 2.0)
    'cover': 'ceb57d81d3a24f58', 'sea_vn': 'c4e3793226c749ee', 'sea_ct': '3bf2db12540358c6',
    'sea_sts': '10e25266510a07a3', 'sea_cranes': 'de29d892ded7628a', 'sea_mhc': '8b6e12bac7a52a0c',
    'river_vn': '4be87504581fc74e', 'river_crane': 'a571e5520b40a925', 'river_barge': '0020a55549ab155b',
    'icd_depot': 'db73f697f4846e44', 'icd_truck': '15813840b99c3841', 'icd_stuff': 'f6e0bb3a2b883fa5',
    'icd_vn': 'f4a8eea92c32faf5',
    'spec_lng': '153b7390e9be6cbf', 'spec_refinery': '6d9cebf2744c98bc', 'spec_tanker': 'd29139a884c79afa',
    'spec_coal': '7fe78dc01b6997e6', 'spec_crew': '988b5b302407b496',
    'fish_nt': '9c8caf63ac708159', 'fish_boats': '8f8a5254dc260133', 'fish_unload': 'f31f280428360bff',
    'basket': '5cc97bc2d8b8ac60', 'height': '9c4f2702b9028df8', 'mooring': 'c76c206f2d7e5cf4',
    'signal': '071a795f385a02ab', 'fire': 'c2442bd364d16b19', 'cpr': '5e031f7ac8e62bce',
    'weld': '8124fbfb01d25d45', 'hazmat': '66a17906548a0d46', 'forklift': 'bf169a24968142e7',
    'lifejacket': '9350f76d7a252e61',
}

LEGEND = '★ DAKO tổ chức & cấp chứng nhận    ◆ phối hợp cơ sở được cấp phép    · thời lượng tối thiểu'

# ---- Đào tạo chứng chỉ vận hành thiết bị, phương tiện chuyên dùng (12 loại, theo thứ tự ưu tiên nhu cầu)
# [khóa, khách hàng, đối tượng học, thời lượng, chứng chỉ]. Sơ cấp: 3 tháng – 1 năm (TT 79/2026/TT-BGDĐT, thay
# TT 42/2015 & 43/2015). Thiết bị thuộc danh mục nghiêm ngặt (TT 36/2019) còn phải có Thẻ an toàn nhóm 3.
SC = 'Sơ cấp · 3 tháng'
SC6 = 'Sơ cấp · 3–6 tháng'
CS3 = 'Chứng chỉ sơ cấp + Thẻ AT nhóm 3'
CS = 'Chứng chỉ sơ cấp'
EQUIP = [
    ['Vận hành xe nâng hàng', 'Hầu hết các cảng', 'Công nhân xếp dỡ, thủ kho', SC, CS3],
    ['Vận hành cầu trục', 'Cảng, kho, xưởng', 'Công nhân kho, xưởng, bảo trì', SC, CS3],
    ['Vận hành cổng trục', 'Cảng tổng hợp', 'Công nhân xếp dỡ bãi, kho hàng', SC, CS3],
    ['Vận hành xe cẩu tự hành', 'Cảng hàng tổng hợp', 'Lái xe có GPLX hạng C trở lên', SC, CS3],
    ['Vận hành xe nâng người', 'Cảng, bảo trì', 'Kỹ thuật bảo trì, làm việc trên cao', SC, CS3],
    ['Vận hành xe xúc lật', 'Cảng hàng rời', 'Công nhân bốc xếp hàng rời', SC, CS],
    ['Vận hành xe đào', 'Cảng hàng rời', 'Công nhân bốc xếp, khai thác bãi', SC, CS],
    ['Vận hành xe đầu kéo cảng', 'Cảng container', 'Lái xe có GPLX hạng CE', '40 giờ ★', 'Chứng nhận DAKO ★'],
    ['Vận hành Reach Stacker', 'Cảng container', 'Lái xe nâng có kinh nghiệm', SC, CS3],
    ['Vận hành cẩu RTG', 'Cảng container', 'Lái cẩu, xe nâng có kinh nghiệm', SC6, CS3],
    ['Vận hành cẩu QC', 'Cảng container · cẩu bờ STS', 'Lái cẩu RTG có kinh nghiệm', SC6, CS3],
    ['Vận hành máy phát điện', 'Các cảng', 'Thợ điện, kỹ thuật cơ điện', SC, CS],
]
EQUIP_LEGEND = 'Sơ cấp 3 tháng – 1 năm (TT 79/2026/TT-BGDĐT)  · Thẻ AT nhóm 3: 24 giờ (NĐ 44/2016)  · ★ chương trình DAKO'
EQUIP_NOTES = ('Đào tạo chứng chỉ vận hành thiết bị, phương tiện chuyên dùng trong cảng – {part}. Trình độ sơ cấp học '
               'từ 3 tháng đến 1 năm theo Thông tư 79/2026/TT-BGDĐT (Quy chế đào tạo trong giáo dục nghề nghiệp, thay '
               'TT 42/2015 và 43/2015); chứng chỉ sơ cấp do cơ sở giáo dục nghề nghiệp đã đăng ký hoạt động cấp. '
               'Thiết bị nâng thuộc danh mục nghiêm ngặt (TT 36/2019) còn phải huấn luyện ATVSLĐ nhóm 3 – Thẻ an toàn '
               '24 giờ. Xe cẩu tự hành, xe đầu kéo, máy xúc, máy đào khi tham gia giao thông đường bộ còn cần giấy '
               'phép lái xe hoặc chứng chỉ bồi dưỡng kiến thức pháp luật giao thông theo Luật TTATGTĐB 2024.')


L44 = 'NĐ 44/2016 (sđ NĐ 140/2018)'
L06 = 'NĐ 44/2016; TT 06/2020'
LQC = 'QCVN 7:2012/BLĐTBXH'
LPC = 'Luật PCCC & CNCH 2024; NĐ 105/2025'
LSC = 'TT 19/2016/TT-BYT'
LHC = 'Luật Hóa chất 2025; NĐ 25/2026'
N3 = 'Thẻ an toàn (nhóm 3) · 2 năm'
DK = 'Chứng nhận DAKO ★'


def atvsld(a1, a2, a3, a4, a5='Nhân viên y tế, sơ cứu của cảng', a6='Thành viên mạng lưới an toàn ở tổ, đội, ca'):
    return [
        ['Nhóm 1 – Người quản lý phụ trách ATVSLĐ', a1, '16 giờ', 'GCN huấn luyện ATVSLĐ · 2 năm', L44],
        ['Nhóm 2 – Người làm công tác ATVSLĐ', a2, '48 giờ', 'GCN huấn luyện ATVSLĐ · 2 năm', 'NĐ 44/2016; Luật ATVSLĐ 2015'],
        ['Nhóm 3 – Công việc yêu cầu nghiêm ngặt', a3, '24 giờ', N3, L06],
        ['Nhóm 4 – Người lao động khác', a4, '16 giờ', 'Sổ theo dõi · huấn luyện lại hằng năm', 'NĐ 44/2016'],
        ['Nhóm 5 – Người làm công tác y tế', a5, '16 giờ', 'GCN huấn luyện ATVSLĐ · 2 năm', L44],
        ['Nhóm 6 – An toàn, vệ sinh viên', a6, '+ 4 giờ', 'GCN huấn luyện ATVSLĐ · 2 năm', 'Luật ATVSLĐ 2015 (Điều 74)'],
    ]


PCCC = ['PCCC & cứu nạn, cứu hộ', 'Người được phân công 8–12 giờ · đội PCCC 16–24 giờ',
        '8–24 giờ', 'Chứng nhận nghiệp vụ PCCC ◆ · bồi dưỡng hằng năm', LPC]
SOCUU = ['Sơ cứu, cấp cứu tại nơi làm việc', 'Người lao động 4 giờ · lực lượng sơ cứu 16 giờ', '4–16 giờ',
         'Sổ theo dõi sơ cứu · hằng năm', LSC]
HOACHAT = ['Huấn luyện an toàn hóa chất', 'Quản lý, thủ kho, người tiếp xúc hóa chất',
           '≥ 8 giờ', 'QĐ công nhận kết quả · 2 năm', LHC]


def ports():
    P = []
    # ------------------------------------------------------------------ 1. CẢNG BIỂN
    P.append(dict(
        k=1, name='Cảng biển', photo='sea_vn', focus=[0.62, 0.5],
        desc='Bến cảng tiếp nhận **tàu biển**: xếp dỡ container, hàng tổng hợp, hàng rời, hàng lỏng — mật độ thiết bị '
             'nâng và phương tiện cao nhất trong các loại cảng.',
        types=[('CB01', 'Container'), ('CB02', 'Tổng hợp'), ('CB03', 'Hàng rời'), ('CB04', 'Hàng lỏng')],
        positions='Lái cẩu bờ STS, RTG, cần trục chân đế · lái xe nâng, reach stacker, đầu kéo · công nhân lashing, '
                  'móc cáp, kiểm đếm · kỹ thuật cơ điện · bảo vệ, an ninh cảng, đội PCCC',
        hazards=[('construction', 'Rơi tải, đứt cáp khi nâng hạ'), ('forklift', 'Va chạm xe nâng – đầu kéo – người'),
                 ('waves', 'Ngã cao, rơi xuống nước'), ('box', 'Hầm hàng: không gian hạn chế'),
                 ('flame', 'Hàng nguy hiểm IMDG, cháy kho bãi'), ('shield-alert', 'An ninh cảng biển (ISPS)')],
        tables=[
            dict(title='Huấn luyện ATVSLĐ bắt buộc – **6 nhóm**', rows=atvsld(
                'Ban giám đốc, trưởng phòng, trưởng ca',
                'Cán bộ an toàn, giám sát hiện trường cầu bến, bãi',
                'Lái cẩu, xe nâng, móc cáp, thợ hàn, thợ điện',
                'Kiểm đếm, điều độ, giao nhận, văn phòng, người học việc')),
            dict(title='An toàn **chuyên ngành cảng biển**', rows=[
                ['Vận hành cẩu bờ STS, cẩu khung RTG/RMG', 'Lái cẩu, phụ cẩu; cần trục chân đế', '24 giờ', N3,
                 'NĐ 44/2016; ' + LQC],
                ['Vận hành xe nâng hàng, reach stacker', 'Lái xe nâng, xe nâng container', '24 giờ', N3,
                 'TT 36/2019 (xe nâng ≥ 1 tấn)'],
                ['Móc cáp, buộc hàng, tín hiệu cẩu', 'Công nhân xếp dỡ, người xi nhan', '24 giờ', N3, LQC],
                ['Chằng buộc container (lashing) trên tàu', 'Công nhân lashing, an toàn trên boong', '16 giờ', DK,
                 'Bộ quy tắc ILO an toàn tại cảng'],
                ['Làm việc trên cao, bảo trì cẩu', 'Kỹ thuật bảo trì', '24 giờ', N3, 'TT 06/2020/TT-BLĐTBXH'],
                ['Không gian hạn chế: hầm hàng, két, bồn', 'Vệ sinh hầm hàng, bảo trì', '24 giờ', N3,
                 'TT 06/2020/TT-BLĐTBXH'],
                ['An toàn điện · hàn, cắt kim loại', 'Thợ điện, thợ hàn', '24 giờ', N3, 'TT 06/2020/TT-BLĐTBXH'],
            ]),
            dict(title='Hàng nguy hiểm, an ninh & **ứng phó khẩn cấp**', rows=[
                PCCC, SOCUU,
                ['Hàng nguy hiểm IMDG – nhân viên trên bờ', 'Xếp dỡ, kiểm đếm, kho bãi', '16 giờ', DK,
                 'Bộ luật IMDG – Chương 1.3'],
                HOACHAT,
                ['Nghiệp vụ cán bộ an ninh cảng biển', 'PFSO · cập nhật kiến thức ≤ 5 năm/lần', '3 ngày',
                 'GCN nghiệp vụ an ninh cảng ◆', 'ISPS; TT 27/2011 (sđ TT 03/2024)'],
                ['Ứng phó tràn dầu · cứu đuối tại cầu cảng', 'Đội ứng cứu, công nhân cầu bến', '8 giờ', DK + ' · diễn tập',
                 'QĐ 12/2021/QĐ-TTg'],
                ['Giao thông nội cảng, an toàn đầu kéo', 'Lái xe đầu kéo, người đi bộ', '8 giờ', DK,
                 'Bộ quy tắc ILO an toàn tại cảng'],
            ]),
        ]))
    # ------------------------------------------------------------------ 2. CẢNG THỦY NỘI ĐỊA
    P.append(dict(
        k=2, name='Cảng thủy nội địa', photo='river_vn', focus=[0.55, 0.5],
        desc='Cảng, bến trên **sông, kênh, hồ** tiếp nhận sà lan, tàu sông: vật liệu xây dựng, nông sản, container '
             'sà lan, xăng dầu — nhiều công việc sát mép nước.',
        types=[('TN01', 'Hàng tổng hợp, VLXD'), ('TN02', 'Container sà lan'), ('TN03', 'Xăng dầu, hóa chất'),
               ('TN04', 'Hành khách, phà')],
        positions='Lái cần trục bánh xích, cẩu nổi, cổng trục · lái xe nâng, máy xúc lật · công nhân bốc xếp, neo '
                  'buộc · thuyền viên neo đậu · nhân viên bến xăng dầu',
        hazards=[('waves', 'Rơi xuống nước, đuối nước'), ('ship', 'Mất ổn định sà lan khi xếp dỡ'),
                 ('footprints', 'Ván cầu, cầu tạm trơn trượt'), ('construction', 'Rơi tải từ cần trục, cẩu nổi'),
                 ('wind', 'Bụi cát, clinker, xi măng'), ('flame', 'Cháy nổ bến xăng dầu')],
        tables=[
            dict(title='Huấn luyện ATVSLĐ bắt buộc – **6 nhóm**', rows=atvsld(
                'Giám đốc cảng, bến; phụ trách khai thác',
                'Cán bộ an toàn, giám sát cầu bến',
                'Lái cần trục, cẩu nổi, xe nâng; móc cáp; thợ điện, hàn',
                'Công nhân bốc xếp, điều độ, giao nhận, thủ kho')),
            dict(title='An toàn **chuyên ngành thủy nội địa**', rows=[
                ['Vận hành cần trục, cẩu nổi, cổng trục', 'Lái cần trục bánh xích, cẩu nổi, phụ cẩu', '24 giờ', N3,
                 'NĐ 44/2016; ' + LQC],
                ['Vận hành xe nâng, máy xúc lật tại bãi', 'Lái xe nâng, máy xúc', '24 giờ', N3, 'TT 36/2019/TT-BLĐTBXH'],
                ['Móc cáp, tín hiệu xếp dỡ từ sà lan', 'Công nhân bốc xếp', '24 giờ', N3, LQC],
                ['Băng tải, phễu rót hàng rời', 'Vận hành băng tải: cát, clinker, nông sản', '8 giờ', DK,
                 'Luật ATVSLĐ 2015'],
                ['Neo buộc, cập bến; an toàn ván cầu', 'Công nhân neo buộc, thuyền viên', '8 giờ',
                 DK, 'NĐ 08/2021/NĐ-CP'],
                ['Làm việc sát mép nước, cứu đuối', 'Toàn bộ công nhân cầu bến', '8 giờ', DK + ' · diễn tập',
                 'Luật GTĐTNĐ; NĐ 08/2021'],
                ['An toàn điện · hàn, cắt kim loại', 'Thợ điện, thợ hàn', '24 giờ', N3, 'TT 06/2020/TT-BLĐTBXH'],
            ]),
            dict(title='Xăng dầu, hóa chất & **ứng phó khẩn cấp**', rows=[
                PCCC, SOCUU,
                ['An toàn phương tiện chở xăng dầu', 'Thuyền viên, nhân viên bến xăng dầu', '45 giờ',
                 'Chứng chỉ chuyên môn đặc biệt ◆', 'TT 64/2024/TT-BGTVT'],
                ['An toàn phương tiện chở hóa chất, khí', 'Thuyền viên, nhân viên bến', 'Theo TT 64',
                 'Chứng chỉ chuyên môn đặc biệt ◆', 'TT 64/2024/TT-BGTVT'],
                HOACHAT,
                ['Ứng phó tràn dầu tại bến', 'Đội ứng cứu sự cố', '8 giờ', DK + ' · diễn tập', 'QĐ 12/2021/QĐ-TTg'],
            ]),
        ]))
    # ------------------------------------------------------------------ 3. CẢNG CẠN ICD
    P.append(dict(
        k=3, name='Cảng cạn ICD', photo='icd_depot', focus=[0.5, 0.5],
        desc='Đầu mối **bãi container, kho CFS, kho ngoại quan** trong nội địa, kết nối cảng biển bằng đường bộ, '
             'đường sắt, đường thủy — xe nâng hoạt động dày đặc.',
        types=[('IC01', 'ICD gắn cảng biển'), ('IC02', 'ICD nội địa, đường sắt'), ('IC03', 'Kho CFS, ngoại quan'),
               ('IC04', 'Depot, sửa chữa container')],
        positions='Lái reach stacker, xe nâng container rỗng · lái xe nâng kho CFS · lái đầu kéo · công nhân đóng rút '
                  'hàng · thợ hàn sửa chữa container · nhân viên kho, kiểm đếm',
        hazards=[('forklift', 'Xe nâng va chạm người đi bộ'), ('container', 'Đổ chồng, rơi container'),
                 ('package-open', 'Hàng đổ sập khi mở cửa container'), ('skull', 'Khí độc trong container hun trùng'),
                 ('flask-conical', 'Hàng nguy hiểm đóng trong container'), ('flame', 'Cháy kho CFS, ngoại quan')],
        tables=[
            dict(title='Huấn luyện ATVSLĐ bắt buộc – **6 nhóm**', rows=atvsld(
                'Giám đốc ICD, trưởng bộ phận khai thác bãi, kho',
                'Cán bộ an toàn, giám sát bãi và kho CFS',
                'Lái reach stacker, xe nâng, cổng trục; thợ hàn; thợ điện',
                'Công nhân đóng rút hàng, kiểm đếm, kho, giao nhận')),
            dict(title='An toàn **chuyên ngành cảng cạn**', rows=[
                ['Vận hành reach stacker, xe nâng vỏ', 'Lái xe nâng container hàng, rỗng', '24 giờ', N3,
                 'TT 36/2019 (xe nâng ≥ 1 tấn)'],
                ['Vận hành xe nâng kho CFS, kho ngoại quan', 'Lái xe nâng trong kho', '24 giờ', N3,
                 'TT 36/2019/TT-BLĐTBXH'],
                ['Vận hành cổng trục bãi RTG/RMG · móc cáp', 'Lái cổng trục, công nhân bãi', '24 giờ', N3, LQC],
                ['Đóng, rút hàng container an toàn', 'Công nhân kho CFS', '8 giờ', DK, 'Bộ quy tắc CTU (IMO/ILO/UNECE)'],
                ['Container hun trùng: đo khí trước khi mở', 'Công nhân kho, kiểm hóa · thông gió', '8 giờ', DK,
                 'Bộ quy tắc CTU; TT 06/2020'],
                ['Sửa chữa container: hàn cắt, trên cao', 'Thợ hàn, thợ sửa chữa container', '24 giờ', N3,
                 'TT 06/2020/TT-BLĐTBXH'],
                ['Giao thông nội bãi, phân luồng xe – người', 'Lái đầu kéo, xe nâng, nhân viên bãi', '8 giờ', DK,
                 'Luật ATVSLĐ 2015'],
            ]),
            dict(title='Hàng nguy hiểm, PCCC & **ứng phó khẩn cấp**', rows=[
                PCCC, SOCUU,
                ['Hàng nguy hiểm trong container (IMDG)', 'Kho CFS, kiểm đếm, điều độ', '16 giờ', DK,
                 'Bộ luật IMDG – Chương 1.3'],
                HOACHAT,
                ['Ứng phó tràn đổ hàng nguy hiểm, hóa chất', 'Đội ứng cứu, tổ trưởng kho', '8 giờ', DK + ' · diễn tập',
                 'Luật Hóa chất 2025'],
            ]),
        ]))
    # ------------------------------------------------------------------ 4. CẢNG CHUYÊN DÙNG
    P.append(dict(
        k=4, name='Cảng chuyên dùng', photo='spec_lng', focus=[0.55, 0.5],
        desc='Bến cảng phục vụ trực tiếp **nhà máy, kho xăng dầu – khí, hóa chất, than, xi măng, nhiệt điện, đóng '
             'tàu** — rủi ro cháy nổ và hóa chất cao nhất.',
        types=[('CD01', 'Xăng dầu, LPG, LNG'), ('CD02', 'Hóa chất'), ('CD03', 'Than, quặng, clinker'),
               ('CD04', 'Cảng nhà máy, đóng tàu')],
        positions='Vận hành cần xuất nhập, bơm, đường ống · vận hành bồn, bình áp lực · vận hành băng tải, máy bốc dỡ '
                  'liên tục · bảo trì, làm việc nóng · đội PCCC chuyên ngành, ứng cứu sự cố',
        hazards=[('flame', 'Cháy nổ hơi xăng dầu, khí hóa lỏng'), ('skull', 'Rò rỉ hóa chất, khí độc H₂S'),
                 ('box', 'Bồn, silo, hầm than: không gian hạn chế'), ('wind', 'Bụi than tự cháy, nổ bụi'),
                 ('zap', 'Tĩnh điện, nguồn gây cháy'), ('droplets', 'Tràn dầu ra môi trường')],
        tables=[
            dict(title='Huấn luyện ATVSLĐ bắt buộc – **6 nhóm**', rows=atvsld(
                'Giám đốc nhà máy, quản đốc bến, trưởng ca',
                'Cán bộ HSE, giám sát an toàn bến và kho bồn',
                'Vận hành bơm, bồn áp lực, cẩu, xe nâng, hàn',
                'Công nhân băng tải, kho bãi, giao nhận, văn phòng')),
            dict(title='An toàn **vận hành chuyên dùng**', rows=[
                ['Vận hành cần xuất nhập, bơm, đường ống', 'Vận hành viên bến xăng dầu – khí', '24 giờ', N3,
                 'TT 06/2020; TT 36/2019'],
                ['Vận hành bồn, bình áp lực, chai khí', 'Vận hành viên kho bồn', '24 giờ', N3,
                 'TT 36/2019/TT-BLĐTBXH'],
                ['Băng tải, máy bốc dỡ liên tục (than, clinker)', 'Vận hành băng tải, ship unloader', '8 giờ', DK,
                 'Luật ATVSLĐ 2015'],
                ['Không gian hạn chế: bồn, silo, hầm than', 'Bảo trì, vệ sinh bồn · đo khí, cứu hộ', '24 giờ', N3,
                 'TT 06/2020/TT-BLĐTBXH'],
                ['Làm việc nóng, kiểm soát nguồn lửa', 'Bảo trì, nhà thầu · tĩnh điện, giấy phép', '8 giờ', DK,
                 'Luật PCCC & CNCH 2024; ISGOTT'],
                ['Cô lập năng lượng: khóa và treo thẻ (LOTO)', 'Kỹ thuật cơ điện', '8 giờ', DK, 'Luật ATVSLĐ 2015'],
                ['Vận hành thiết bị nâng, xe nâng tại bến', 'Lái cẩu, xe nâng', '24 giờ', N3, LQC],
            ]),
            dict(title='Hóa chất, cháy nổ & **ứng phó sự cố**', rows=[
                ['PCCC & CNCH – chữa cháy bồn, bọt foam', 'Người được phân công 8–12 giờ · đội PCCC 16–24 giờ',
                 '16–24 giờ', 'Chứng nhận nghiệp vụ PCCC ◆ · bồi dưỡng hằng năm', LPC],
                ['Sơ cứu: bỏng, ngạt khí, nhiễm độc', 'Người lao động 4 giờ · lực lượng sơ cứu 16 giờ', '4–16 giờ',
                 'Sổ theo dõi sơ cứu · hằng năm', LSC],
                HOACHAT,
                ['Ứng phó sự cố hóa chất', 'Đội ứng cứu, ca vận hành', '8 giờ', DK + ' · diễn tập', 'Luật Hóa chất 2025'],
                ['Ứng phó sự cố tràn dầu', 'Đội ứng cứu tràn dầu', '8 giờ', DK + ' · diễn tập', 'QĐ 12/2021/QĐ-TTg'],
                ['Khí độc H₂S, thiết bị thở và đo khí', 'Vận hành, bảo trì', '8 giờ', DK, 'Luật ATVSLĐ 2015'],
                ['An ninh bến cảng (nếu áp dụng ISPS)', 'Cán bộ an ninh bến', '3 ngày', 'GCN nghiệp vụ an ninh cảng ◆',
                 'TT 27/2011 (sđ TT 03/2024)'],
            ]),
        ]))
    # ------------------------------------------------------------------ 5. CẢNG CÁ
    P.append(dict(
        k=5, name='Cảng cá', photo='fish_nt', focus=[0.5, 0.6],
        desc='Cảng dành cho **tàu cá**: bốc dỡ, phân loại, bảo quản thủy sản, cấp nước đá, nhiên liệu; cảng chỉ định '
             'còn xác nhận nguồn gốc thủy sản chống khai thác IUU.',
        types=[('CC01', 'Cảng cá loại I'), ('CC02', 'Cảng cá loại II, III'), ('CC03', 'Khu neo đậu tránh bão'),
               ('CC04', 'Cảng cá chỉ định (IUU)')],
        positions='Công nhân bốc xếp thủy sản · vận hành kho lạnh, máy đá NH₃ · lái xe nâng, tời · cấp dầu, nước đá · '
                  'ban quản lý cảng, nhân viên kiểm soát tàu cá',
        hazards=[('waves', 'Trơn trượt, rơi xuống nước'), ('snowflake', 'Rò rỉ NH₃ ở kho lạnh, máy đá'),
                 ('thermometer-snowflake', 'Kẹt trong kho lạnh, hạ thân nhiệt'),
                 ('package', 'Bốc vác nặng, tư thế xấu'), ('zap', 'Điện trong môi trường ẩm ướt'),
                 ('fuel', 'Cháy nổ bến cấp dầu')],
        tables=[
            dict(title='Huấn luyện ATVSLĐ bắt buộc – **6 nhóm**', rows=atvsld(
                'Ban quản lý cảng cá, doanh nghiệp khai thác cảng',
                'Cán bộ an toàn, giám sát cầu cảng và kho lạnh',
                'Vận hành lạnh, máy đá, xe nâng, tời, thợ điện',
                'Bốc xếp, chợ đấu giá, cấp nước đá, nhiên liệu')),
            dict(title='An toàn **chuyên ngành cảng cá**', rows=[
                ['Vận hành hệ thống lạnh, máy đá NH₃', 'Vận hành viên kho lạnh, máy đá', '24 giờ', N3,
                 'TT 36/2019; TT 06/2020'],
                ['Vận hành xe nâng, tời, cẩu bốc dỡ thủy sản', 'Lái xe nâng, tời', '24 giờ', N3, LQC],
                ['Bốc xếp thủ công an toàn, chống trơn trượt', 'Công nhân bốc xếp', '8 giờ', DK, 'Luật ATVSLĐ 2015'],
                ['Làm việc sát mép nước, cứu đuối', 'Toàn bộ công nhân cầu cảng', '8 giờ', DK + ' · diễn tập',
                 'Luật Thủy sản 2017'],
                ['An toàn điện trong môi trường ẩm ướt', 'Thợ điện, vận hành máy', '24 giờ', N3, 'TT 06/2020/TT-BLĐTBXH'],
                ['An toàn thực phẩm khi bốc dỡ thủy sản', 'Bốc xếp, kho, chợ đấu giá', '8 giờ', DK,
                 'Luật ATTP 2010; NĐ 15/2018'],
            ]),
            dict(title='NH₃, PCCC & **ứng phó khẩn cấp**', rows=[
                PCCC,
                ['Sơ cứu: đuối nước, ngạt NH₃, hạ thân nhiệt', 'Người lao động 4 giờ · lực lượng sơ cứu 16 giờ',
                 '4–16 giờ', 'Sổ theo dõi sơ cứu · hằng năm', LSC],
                ['Ứng phó rò rỉ NH₃, cứu người trong kho lạnh', 'Vận hành kho lạnh, đội ứng cứu', '8 giờ',
                 DK + ' · diễn tập', 'Luật Hóa chất 2025'],
                HOACHAT,
                ['Kiểm soát tàu cá, chống khai thác IUU', 'Xác nhận nguồn gốc · cảng cá chỉ định', '8 giờ', DK,
                 'Luật Thủy sản 2017; NĐ 37/2024'],
                ['Ứng phó tràn dầu tại cảng cá', 'Đội ứng cứu sự cố', '8 giờ', DK + ' · diễn tập', 'QĐ 12/2021/QĐ-TTg'],
            ]),
        ]))
    return P


def notes_port(p):
    return (f'{p["name"]}: giới thiệu đặc điểm, phân loại theo hoạt động ({", ".join(c for c, _ in p["types"])}) và các '
            f'vị trí cần đào tạo. Nhấn vào thẻ số ở góc trên để chuyển sang loại cảng khác, hoặc nút "Danh mục loại '
            f'cảng" để quay lại.')


def build():
    S = []
    S.append(dict(
        slide='cover', id='cover', photo='cover', focus=[0.5, 0.55],
        kicker='Hồ sơ năng lực · Danh mục đào tạo',
        title='GIẢI PHÁP ĐÀO TẠO\nAN TOÀN TỔNG THỂ\nCHO **DOANH NGHIỆP CẢNG**',
        sub='Huấn luyện đúng luật, đúng vị trí công việc — cho **5 loại hình cảng**: cảng biển, cảng thủy nội địa, '
            'cảng cạn ICD, cảng chuyên dùng, cảng cá.',
        chips=['ATVSLĐ 6 nhóm', 'PCCC & sơ cứu', 'Chuyên ngành cảng', 'Quản lý chứng nhận'],
        footer='**0827.695.368 · 0968.702.701**   ·   dako.jsc@gmail.com   ·   TP.HCM – Nha Trang – Hà Nội',
        notes='Kính chào Quý khách. DAKO trân trọng giới thiệu giải pháp đào tạo an toàn tổng thể cho doanh nghiệp cảng: '
              'một bộ hồ sơ dùng để tư vấn, làm danh mục khóa học và làm cơ sở báo giá, kế hoạch đào tạo.'))
    S.append(dict(
        slide='about', id='about', kicker='Về DAKO',
        title='DAKO – đối tác **huấn luyện an toàn** của doanh nghiệp cảng',
        lead='Công ty Cổ phần Kỹ thuật Hàng hải DAKO tổ chức huấn luyện an toàn, vệ sinh lao động theo giấy phép, với '
             'chương trình bài bản, gắn chặt thực tiễn sản xuất của từng doanh nghiệp.',
        items=[['graduation-cap', 'Huấn luyện ATVSLĐ đủ 6 nhóm', 'Cấp GCN, Thẻ an toàn, sổ theo dõi đúng quy định'],
               ['flame', 'PCCC, sơ cấp cứu, ứng phó sự cố', 'Lý thuyết gắn thực hành, diễn tập tại hiện trường'],
               ['clipboard-check', 'Kiểm định, quan trắc môi trường lao động', 'Dịch vụ đi kèm cho thiết bị nghiêm ngặt'],
               ['ship', 'Nền tảng kỹ thuật hàng hải', 'Am hiểu tàu, thiết bị và quy trình khai thác cảng']],
        photos=['sea_mhc', 'cpr', 'fire'],
        stats=[['2016', 'năm thành lập'], ['03', 'văn phòng'], ['6/6', 'nhóm ATVSLĐ'], ['05', 'loại hình cảng']],
        notes='DAKO thành lập năm 2016, có văn phòng tại TP.HCM, Nha Trang và Hà Nội; tổ chức huấn luyện đủ 6 nhóm '
              'ATVSLĐ, kèm PCCC, sơ cứu và các khóa chuyên ngành cảng.'))
    S.append(dict(
        slide='legal', kicker='Pháp lý doanh nghiệp', title='Hoạt động **đúng giấy phép**, đúng ngành nghề',
        docs=['gpdkkd', 'xn1', 'xn2'],
        facts=[['Tên doanh nghiệp', 'Công ty CP Kỹ thuật Hàng hải DAKO\nDAKO MARINE TECHNOLOGY JSC'],
               ['Mã số doanh nghiệp', '0313642407'],
               ['Đăng ký lần đầu', '29/01/2016 · TP. Hồ Chí Minh'],
               ['Trụ sở chính', 'Số 28, đường D9, P. An Khánh, TP.HCM'],
               ['Người đại diện', 'Bà Phạm Thị Thu Thanh – Giám đốc'],
               ['Ngành nghề', '7490 · Huấn luyện ATVSLĐ\n8559 · Huấn luyện PCCC, sơ cứu\n'
                              '8299 · Kiểm định thiết bị']],
        caption='Giấy chứng nhận đăng ký doanh nghiệp và Giấy xác nhận thay đổi ngành nghề kinh doanh (10/11/2025).',
        notes='Thông tin pháp lý theo Giấy chứng nhận đăng ký doanh nghiệp số 0313642407 và Giấy xác nhận thay đổi nội '
              'dung đăng ký doanh nghiệp ngày 10/11/2025 (bổ sung ngành 7490, 8559, 8299).'))
    S.append(dict(
        slide='values', kicker='Một bộ hồ sơ – ba giá trị',
        title='Tài liệu dùng cho **tư vấn, chào bán và triển khai**',
        items=[dict(photo='sea_ct', title='Căn cứ tư vấn cho Ban Giám đốc',
                    text='Xác định **nghĩa vụ huấn luyện** theo loại cảng và vị trí công việc; chỉ ra rủi ro và '
                         'khoảng trống tuân thủ cho Ban Giám đốc, phòng Nhân sự – An toàn.'),
               dict(photo='signal', title='Danh mục sản phẩm đào tạo',
                    text='Mỗi loại cảng có **bộ khóa học chuẩn**: tên khóa, đối tượng, thời lượng, giấy tờ được cấp, '
                         'căn cứ pháp lý — sẵn sàng chào bán và ký hợp đồng.'),
               dict(photo='gcn_bia', focus=[0.5, 0.55], title='Kế hoạch – báo giá – chứng nhận',
                    text='Từ **ma trận vị trí × khóa học**, DAKO lập kế hoạch năm, báo giá và quản lý hạn GCN, Thẻ an '
                         'toàn, nhắc tái huấn luyện.')],
        notes='Bộ tài liệu này phục vụ đồng thời ba mục đích: căn cứ tư vấn cho lãnh đạo cảng, danh mục sản phẩm để chào '
              'bán, và cơ sở lập kế hoạch, báo giá, quản lý chứng nhận cho từng cảng.'))
    S.append(dict(
        slide='risks', kicker='Vì sao cảng cần đào tạo tổng thể',
        title='Cảng là môi trường **rủi ro cao** mỗi ca làm việc',
        items=[dict(photo='sea_cranes', icon='construction', title='Nâng hạ: rơi tải, đứt cáp'),
               dict(photo='forklift', icon='forklift', title='Xe nâng, đầu kéo va chạm người'),
               dict(photo='height', icon='hard-hat', title='Làm việc trên cao, bảo trì'),
               dict(photo='mooring', icon='life-buoy', title='Neo buộc: rơi xuống nước'),
               dict(photo='fire', icon='flame', title='Cháy nổ kho bãi, hàng nguy hiểm'),
               dict(photo='hazmat', icon='flask-conical', title='Hóa chất, khí độc, không gian hạn chế')],
        law='**Luật ATVSLĐ 2015 (Điều 14):** người lao động phải được huấn luyện khi tuyển dụng, trước khi giao việc '
            'và định kỳ — thiếu huấn luyện là vi phạm, bị xử phạt và tăng trách nhiệm khi có tai nạn.',
        notes='Mỗi loại cảng có những rủi ro đặc thù: thiết bị nâng, xe nâng, làm việc trên cao, sát mép nước, cháy nổ, '
              'hóa chất. Luật yêu cầu huấn luyện trước khi giao việc và định kỳ.'))
    S.append(dict(
        slide='framework', kicker='Khung pháp lý', title='Sáu trụ cột **pháp lý** DAKO bám sát',
        items=[dict(icon='hard-hat', title='An toàn, vệ sinh lao động',
                    text='Luật ATVSLĐ 2015 · **NĐ 44/2016** (sđ 2018, 2023) · TT 06/2020 · TT 36/2019'),
               dict(icon='flame', title='PCCC & cứu nạn, cứu hộ',
                    text='Luật PCCC & CNCH **số 55/2024/QH15** · **NĐ 105/2025/NĐ-CP**, hiệu lực 01/07/2025'),
               dict(icon='heart-pulse', title='Sơ cứu, cấp cứu',
                    text='**TT 19/2016/TT-BYT**: huấn luyện người lao động và lực lượng sơ cứu tại nơi làm việc'),
               dict(icon='flask-conical', title='Hóa chất',
                    text='Luật Hóa chất **số 69/2025/QH15** · **NĐ 25/2026/NĐ-CP**: huấn luyện 3 nhóm, định kỳ 2 năm'),
               dict(icon='ship', title='Hàng hải & cảng biển',
                    text='Bộ luật Hàng hải 2015 · ISPS: **TT 27/2011** (sđ TT 03/2024) · Bộ luật IMDG – hàng nguy hiểm'),
               dict(icon='anchor', title='Thủy nội địa · ICD · cảng cá',
                    text='NĐ 08/2021 · **TT 64/2024** (chứng chỉ chuyên môn đặc biệt) · NĐ 38/2017 · Luật Thủy sản '
                         '2017, NĐ 37/2024')],
        legend=[['★', 'DAKO tổ chức huấn luyện & cấp chứng nhận'], ['◆', 'Phối hợp cơ sở được cấp phép chuyên ngành']],
        notes='Danh mục khóa học dựa trên 6 nhóm văn bản pháp lý. Một số chứng nhận chuyên ngành (an ninh cảng biển, '
              'chứng chỉ chuyên môn đặc biệt thủy nội địa) phải do cơ sở đủ điều kiện cấp — DAKO phối hợp thực hiện.'))
    P = ports()
    S.append(dict(
        slide='catalog', id='catalog', kicker='Danh mục loại cảng', title='5 loại cảng – **5 bộ giải pháp đào tạo**',
        lead='Bấm vào từng loại cảng để mở danh mục khóa học, thời lượng, giấy tờ được cấp và căn cứ pháp lý.',
        ports=[dict(name=p['name'], photo=p['photo'], focus=p['focus'], desc=d) for p, d in zip(P, [
            'Container, tổng hợp, hàng rời, hàng lỏng', 'Bến sông, sà lan, VLXD, xăng dầu',
            'Bãi container, kho CFS, depot', 'Xăng dầu, khí, hóa chất, than',
            'Cảng cá, kho lạnh, chợ đấu giá'])],
        hint='Ở mỗi trang loại cảng: thẻ số 1–5 để chuyển nhanh · nút ‹ DANH MỤC LOẠI CẢNG để quay lại trang này',
        notes='Trang điều hướng chính. Nhấn vào ảnh loại cảng để mở bộ khóa học tương ứng.'))
    for p in P:
        S.append(dict(slide='port', id=f'port{p["k"]}', k=p['k'], name=p['name'], photo=p['photo'], focus=p['focus'],
                      kicker=f'Loại cảng 0{p["k"]}', desc=p['desc'], types=p['types'], positions=p['positions'],
                      hazards=p['hazards'], notes=notes_port(p)))
        n = len(p['tables'])
        for i, t in enumerate(p['tables']):
            S.append(dict(slide='courses', k=p['k'], photo=p['photo'], focus=p['focus'],
                          kicker=f'0{p["k"]} · {p["name"]} · bảng {i + 1}/{n}', title=t['title'], rows=t['rows'],
                          legend=LEGEND,
                          notes=f'{p["name"]} – bảng {i + 1}/{n}: {t["title"].replace("**", "")}. Thời lượng là tối '
                                f'thiểu theo quy định; các khóa ★ theo khung DAKO, điều chỉnh sau khảo sát.'))
    S.append(dict(
        slide='matrix', kicker='Ma trận đào tạo theo vị trí · ví dụ cảng container (CB01)',
        title='Từ vị trí công việc đến **kế hoạch và báo giá**',
        cols=['ATVSLĐ\nnhóm 1-2-4', 'Thẻ AT\nnhóm 3', 'Cẩu bờ\nRTG', 'Xe nâng\nreach st.', 'Móc cáp\ntín hiệu',
              'Lashing\n', 'Hàng\nIMDG', 'PCCC\nCNCH', 'Sơ cứu\n', 'An ninh\ncảng'],
        rows=[['Ban giám đốc, trưởng bộ phận', ['x', '', '', '', '', '', '', 'x', '', 'o']],
              ['Cán bộ an toàn, giám sát', ['x', '', '', '', '', '', 'x', 'x', 'x', 'o']],
              ['Lái cẩu bờ, RTG', ['', 'x', 'x', '', 'o', '', '', '', 'x', '']],
              ['Lái xe nâng, reach stacker', ['', 'x', '', 'x', '', '', 'o', '', 'x', '']],
              ['Công nhân móc cáp, lashing', ['', 'x', '', '', 'x', 'x', 'o', '', 'x', '']],
              ['Kỹ thuật cơ điện, bảo trì', ['', 'x', '', '', '', '', '', 'o', 'x', '']],
              ['Kiểm đếm, giao nhận, điều độ', ['x', '', '', '', '', '', 'o', '', 'x', '']],
              ['Bảo vệ, kiểm soát cổng', ['x', '', '', '', '', '', '', 'x', 'x', 'x']],
              ['Đội PCCC, ứng cứu sự cố', ['x', '', '', '', '', '', 'o', 'x', 'x', '']]],
        legend='**●** bắt buộc   **○** khuyến nghị   · DAKO lập ma trận riêng cho từng cảng sau khảo sát: cơ sở cho kế '
               'hoạch năm, báo giá, quản lý chứng nhận',
        notes='Ma trận mẫu cho cảng container: mỗi vị trí công việc cần những khóa nào. Đây là công cụ để lập kế hoạch '
              'đào tạo năm và báo giá theo số học viên.'))
    S.append(dict(
        slide='certs', id='certs', kicker='Giấy tờ được cấp · quản lý chứng nhận',
        title='Đúng mẫu, đúng hạn – **sẵn sàng thanh tra**',
        rows=[['GCN huấn luyện ATVSLĐ', 'Nhóm 1, 2, 5, 6', '2 năm · định kỳ ≥ 50%'],
              ['Thẻ an toàn lao động', 'Nhóm 3, ghi rõ công việc', '2 năm'],
              ['Sổ theo dõi huấn luyện', 'Nhóm 4', 'Hằng năm'],
              ['Chứng nhận PCCC & CNCH ◆', 'Người phân công, đội PCCC', '5 năm · bồi dưỡng/năm'],
              ['Sổ theo dõi sơ cứu', 'NLĐ, lực lượng sơ cứu', 'Hằng năm'],
              ['QĐ công nhận – hóa chất', 'Nhóm 1–3 (NĐ 25/2026)', '2 năm · lưu hồ sơ 3 năm'],
              ['Chứng chỉ chuyên ngành ◆', 'An ninh cảng, tàu xăng dầu', 'Theo chuyên ngành']],
        images=[['gcn_trong', 'GCN huấn luyện ATVSLĐ · nhóm 1, 2, 5, 6'],
                ['the_n3', 'Thẻ an toàn · nhóm 3 · xếp dỡ tại cảng']],
        note='DAKO lập sổ cấp, theo dõi hạn hiệu lực và **nhắc tái huấn luyện trước 30 ngày**.',
        notes='Các loại giấy tờ được cấp và thời hạn hiệu lực. Bên phải là mẫu thật của DAKO: Giấy chứng nhận huấn '
              'luyện ATVSLĐ (số DAKO-N2-12/2026, hiệu lực 2 năm — đã che thông tin cá nhân của học viên) và mẫu '
              'Thẻ an toàn lao động nhóm 3 cho công việc xếp dỡ hàng hóa trên tàu/cầu cảng (số DAKO-N3-02/2026).'))
    for part, (rows, start, photo, focus) in enumerate(((EQUIP[:6], 1, 'forklift', [0.5, 0.5]),
                                                       (EQUIP[6:], 7, 'sea_cranes', [0.5, 0.45])), start=1):
        S.append(dict(
            slide='equipment', id=f'equip{part}', kicker=f'Đào tạo chứng chỉ vận hành · {part}/2',
            title='Vận hành **thiết bị, phương tiện chuyên dùng**',
            lead=('12 chương trình theo thứ tự ưu tiên nhu cầu tại cảng – từ xe nâng hàng đến cẩu QC.' if part == 1
                  else 'Thiết bị container, hàng rời và nguồn điện – kèm Thẻ an toàn nhóm 3 khi bắt buộc.'),
            rows=rows, start=start, photo=photo, focus=focus, legend=EQUIP_LEGEND,
            notes=EQUIP_NOTES.format(part=f'phần {part}/2, khóa {start:02d}–{start + len(rows) - 1:02d}')))
    S.append(dict(
        slide='process', kicker='Quy trình triển khai', title='Năm bước từ **khảo sát đến chứng nhận**',
        steps=[['scan-search', 'Khảo sát hiện trạng', 'Loại hình cảng, vị trí công việc, thiết bị, hồ sơ hiện có.'],
               ['grid-3x3', 'Ma trận & báo giá', 'Ma trận theo vị trí; kế hoạch năm, báo giá theo học viên.'],
               ['graduation-cap', 'Huấn luyện tại cảng', 'Lý thuyết gắn thực hành trên thiết bị của chính cảng.'],
               ['badge-check', 'Sát hạch, chứng nhận', 'Kiểm tra đạt; cấp GCN, Thẻ an toàn, sổ theo dõi.'],
               ['calendar-clock', 'Quản lý & tái huấn luyện', 'Lưu hồ sơ, theo dõi hạn, nhắc huấn luyện định kỳ.']],
        deliver_label='HỒ SƠ BÀN GIAO CHO CẢNG',
        deliverables=['Kế hoạch huấn luyện năm', 'Ma trận đào tạo theo vị trí', 'Báo giá theo khóa, học viên',
                      'Danh sách, điểm danh', 'GCN · Thẻ an toàn · Sổ theo dõi', 'Báo cáo nhắc hạn'],
        notes='Năm bước triển khai và bộ hồ sơ bàn giao: đây cũng là căn cứ để lập báo giá cho từng cảng.'))
    S.append(dict(
        slide='gallery', kicker='Thực hành tại hiện trường', title='Huấn luyện **gắn với hiện trường cảng**',
        items=[['fire', 'Diễn tập chữa cháy tại cảng'], ['cpr', 'Thực hành CPR – AED'],
               ['hazmat', 'Diễn tập ứng phó hóa chất'], ['basket', 'Chuyển người bằng giỏ cẩu'],
               ['signal', 'Tín hiệu, xi nhan cẩu'], ['weld', 'Hàn cắt an toàn'],
               ['mooring', 'Neo buộc, làm việc sát nước'], ['lifejacket', 'Phao áo cứu sinh']],
        notes='Các nội dung thực hành DAKO đưa vào khóa học: diễn tập chữa cháy, sơ cứu CPR – AED, ứng phó hóa chất, '
              'giỏ cẩu, tín hiệu cẩu, hàn cắt, neo buộc, phao áo cứu sinh (ảnh minh họa hiện trường).'))
    S.append(dict(
        slide='contact', id='contact', kicker='Hệ thống văn phòng', title='Sẵn sàng **đồng hành** cùng doanh nghiệp '
                                                                          'cảng',
        offices=[dict(name='Trụ sở TP. Hồ Chí Minh', lonlat=[106.72, 10.80],
                      address='Số 28, đường D9, P. An Khánh, TP. Hồ Chí Minh'),
                 dict(name='Văn phòng Nha Trang', lonlat=[109.19, 12.24],
                      address='B19-03 KĐT An Bình Tân, P. Nam Nha Trang, tỉnh Khánh Hòa'),
                 dict(name='Văn phòng Hà Nội', lonlat=[105.80, 21.00],
                      address='Tầng 12, tòa nhà Diamond Flower, 48 Lê Văn Lương, P. Yên Hòa, TP. Hà Nội')],
        contacts=[['phone', '0827.695.368  ·  0968.702.701'], ['mail', 'dako.jsc@gmail.com']],
        notes='Ba văn phòng tại TP.HCM, Nha Trang và Hà Nội, sẵn sàng khảo sát và huấn luyện tại cảng.'))
    S.append(dict(
        slide='closing', photo='cover', focus=[0.5, 0.55], title='Cảm ơn Quý khách',
        sub='An toàn hôm nay – **phát triển bền vững** ngày mai',
        contacts=['0827.695.368', '0968.702.701', 'dako.jsc@gmail.com'],
        notes='Cảm ơn Quý khách đã lắng nghe. DAKO sẵn sàng khảo sát và đề xuất kế hoạch đào tạo cho cảng.'))
    return S


if __name__ == '__main__':
    data = dict(template='M08', title='DAKO – Đào tạo an toàn cho doanh nghiệp cảng', photos=PHOTOS,
                bg_photo='3bf2db12540358c6',
                credit_intro='Ảnh cảng và hiện trường: Open Images (Flickr, giấy phép CC BY 2.0) — tác giả ghi bên dưới. '
                             'Giấy tờ pháp lý, Giấy chứng nhận huấn luyện ATVSLĐ và Thẻ an toàn lao động: tư liệu của '
                             'DAKO (đã che thông tin cá nhân của học viên).',
                slides=build())
    out = os.path.join(HERE, 'content.json')
    json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', out, len(data['slides']), 'slides')
