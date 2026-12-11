# TRIP MONOGATARI --- GAMEPLAY DESIGN V2.1

## Định hướng Gameplay đa nhánh: Combat, Lifestyle, Exploration & Collection

**Phiên bản:** 2.1\
**Trạng thái:** **`IMPLEMENTED`** *(chờ `TESTING` trên Paper 26.3 — xem [`../STATUS.md`](../STATUS.md))*\
**Lưu ý đồng bộ (`STATUS.md`):** Hệ thống 4 nhánh (Combat · Lifestyle · Exploration · Collection) và giữ nguyên `Crop & Kettle v1.4` + `28` loài cá đã `IMPLEMENTED`. Riêng phần **`SOL: Carrot` `+2 HP / +20 HP` bên dưới đã `SUPERSEDED`** — server đã bỏ cộng máu SOL, giữ phạm vi `40` món làm mốc sưu tầm Lifestyle thuần túy thưởng EXP.\
**Phạm vi:** Điều chỉnh triết lý gameplay và cách đánh giá các hệ thống
hiện có trên Paper 26.3\
**Tài liệu liên quan:** [`../STATUS.md`](../STATUS.md),
`AM_THUC_VA_CAU_CA_STEP6.md`, `DOI_CHIEU_32_CHUONG_QUEST_GOC.md`

------------------------------------------------------------------------

# 1. Mục tiêu của bản cập nhật

Bản Gameplay Update V2 trước đây tập trung khá nhiều vào Boss, chiến
đấu, trang bị và cân bằng sức mạnh. Cách tiếp cận đó chưa phản ánh đầy
đủ định hướng của Trip Monogatari.

Trip Monogatari không chỉ là một server RPG nơi người chơi liên tục săn
Boss để tăng sức mạnh. Đây còn là một thế giới sinh tồn và khám phá, nơi
người chơi có thể tự chọn hoạt động mà mình yêu thích.

Một người chơi có thể dành thời gian săn Boss và chinh phục Dungeon. Một
người khác có thể chỉ trồng trọt, nấu ăn, câu cá, xây nhà và sưu tầm vật
phẩm. Cả hai phong cách đều phải có giá trị và đều có lý do để tiếp tục
chơi trên server.

**Mục tiêu của V2.1:** Xây dựng nhiều nhánh trải nghiệm song song, có
thể giao thoa nhưng không ép buộc người chơi phải tham gia tất cả.

------------------------------------------------------------------------

# 2. Triết lý thiết kế cốt lõi

## 2.1. Nhiều cách chơi, một thế giới chung

Trip Monogatari có bốn nhánh trải nghiệm chính:

1.  **Combat:** Chiến đấu, săn Boss, Dungeon, trang bị và thử thách.
2.  **Lifestyle:** Nông nghiệp, ẩm thực, câu cá và các hoạt động sinh
    hoạt.
3.  **Exploration:** Khám phá thế giới, biome, công trình, khảo cổ và
    các chiều không gian.
4.  **Collection:** Sưu tầm vật phẩm, cá, món ăn, đĩa nhạc, cổ vật và
    thành tựu.

Các nhánh có thể giao thoa ở một số điểm, nhưng không được thiết kế theo
kiểu nhánh này là điều kiện bắt buộc để tận hưởng nhánh kia.

## 2.2. Không ép người chơi chiến đấu

Người chơi không thích chiến đấu vẫn phải có thể: - Trồng trọt và thu
hoạch. - Chế biến các món ăn theo hệ thống gốc. - Câu cá ở Overworld,
Nether và The End. - Sưu tầm cá, món ăn, công thức và vật phẩm. - Khám
phá biome, công trình và cảnh quan. - Xây dựng nhà cửa, trang trí và tạo
không gian sinh hoạt. - Hoàn thành các mục tiêu sưu tầm và thành tựu phù
hợp.

Không yêu cầu người chơi phải hạ Boss để mở khóa các hoạt động sinh hoạt
cơ bản.

## 2.3. Không ép người chơi làm nông để đánh Boss

Người chơi tập trung vào Combat không nên bị buộc phải: - Thu thập hàng
trăm món ăn. - Hoàn thành toàn bộ công thức nấu ăn. - Câu đủ mọi loài
cá. - Hoàn thành các bộ sưu tập Lifestyle.

Các nội dung đó không được trở thành điều kiện bắt buộc để tiếp cận Boss
hoặc tiến trình chiến đấu chính, trừ khi một nhiệm vụ cụ thể có lý do
nội dung rõ ràng và không khóa tiến trình cốt lõi.

## 2.4. Không phải phần thưởng nào cũng cần tăng sức mạnh

Phần thưởng của các nhánh Lifestyle, Exploration và Collection có thể
là: - Advancement và danh hiệu. - Bộ sưu tập, vật phẩm trưng bày. - Nội
dung trang trí. - Công thức hoặc khám phá mới thuộc hệ thống gốc. -
Thành tích cá nhân và mục tiêu dài hạn. - Phần thưởng mang giá trị thẩm
mỹ hoặc kỷ niệm.

Không cần biến mọi hoạt động thành cách tăng DPS, HP hoặc chỉ số chiến
đấu.

------------------------------------------------------------------------

# 3. Bốn nhánh gameplay

## 3.1. Combat --- Chiến đấu và chinh phục

**Đối tượng:** Người chơi thích thử thách, chiến đấu, phối hợp đội nhóm
và săn phần thưởng.

Nội dung: - 20 Boss và các cấp độ thử thách. - Dungeon, Raid Boss và
World Boss. - Hệ thống vũ khí, pháp khí, khiên, giáp và Curios. - Tiến
trình The End, Stellarity và các khu vực nguy hiểm. - Cơ chế chiến đấu,
phase Boss, phần thưởng và thành tựu.

Nguyên tắc: - Boss cần có bản sắc chiến đấu riêng. - Cân bằng HP, sát
thương, telegraph và party scaling. - Phần thưởng Boss cần có giá trị
nhưng không được khiến mọi nhánh khác trở nên vô nghĩa. - Không dùng nội
dung Lifestyle làm rào cản bắt buộc cho tiến trình Boss.

## 3.2. Lifestyle --- Sinh hoạt, nông nghiệp và ẩm thực

**Đối tượng:** Người chơi thích xây dựng cuộc sống, trồng trọt, nấu ăn
và tận hưởng nhịp chơi thư giãn.

### Crop & Kettle v1.4

-   Giữ nguyên cơ chế gốc của datapack.
-   Giữ nguyên các món ăn, nguyên liệu, công thức và trạm chế biến theo
    thiết kế hiện có.
-   Hệ thống có hơn 200 món ăn theo tài liệu dự án.
-   Không tự ý thêm cấp độ đầu bếp, cây kỹ năng nấu ăn, chỉ số nấu ăn
    hoặc buff mới nếu chưa có yêu cầu thiết kế riêng.
-   Không biến toàn bộ món ăn thành điều kiện bắt buộc của tiến trình
    Boss.

Crop & Kettle được giữ như một hệ thống ẩm thực độc lập để người chơi
khám phá và sử dụng theo nhu cầu.

### SOL: Carrot

Theo tài liệu Step 6: - Theo dõi 40 món ăn khác nhau. - Gồm 24 món
Vanilla và 16 loài cá đặc sản. - Dùng advancement
`minecraft:consume_item`. - Mỗi 4 món mới đã ăn cộng `+2 HP` tối đa. -
Mốc 40 món đạt tối đa `+20 HP`.

SOL là một mục tiêu tiến trình tùy chọn dành cho người thích khám phá sự
đa dạng ẩm thực. Không nên diễn giải thành yêu cầu mọi người chơi phải
hoàn thành 40 món mới có thể tham gia nội dung chính.

**Lưu ý phạm vi:** 200+ món của Crop & Kettle không đồng nghĩa tất cả
đều được tính vào SOL. Giữ đúng phạm vi 40 món như tài liệu hiện tại,
trừ khi dự án có thay đổi được xác nhận.

## 3.3. Fishing --- Câu cá như một hoạt động độc lập

Câu cá không chỉ là nguồn nguyên liệu cho chiến đấu. Đây cũng là một
hoạt động thư giãn, khám phá và sưu tầm.

Theo tài liệu Step 6, hệ thống có 28 loài cá trên ba chiều không gian:

  Khu vực     Hệ thống                          Số loài cá
  ----------- ------------------------------- ------------
  Overworld   Aquaculture 2                             10
  Nether      Nether Depths Upgrade                      6
  The End     Stellarity 6.0.1 Void Fishing             12
  **Tổng**                                          **28**

Các nguyên tắc: - Giữ tương thích với hệ thống câu cá gốc của các
mod/datapack liên quan. - Không ghi đè loot table câu cá vanilla hoặc
Stellarity nếu thiết kế hiện tại yêu cầu tránh can thiệp. - Cá có thể
phục vụ nấu ăn, sưu tầm và khám phá. - Hiệu ứng của cá Nether được giữ
theo thiết kế hiện tại. - Void Fishing của Stellarity tiếp tục sử dụng
hệ thống gốc. - Không bắt buộc người chơi phải câu đủ 28 loài để tham
gia Boss.

## 3.4. Exploration --- Khám phá thế giới

**Đối tượng:** Người chơi thích đi xa, tìm địa điểm mới và khám phá bí
mật.

Nội dung có thể bao gồm: - Biome từ Stellarity, Nullscape, Terralith và
Incendium. - Công trình, dungeon và địa điểm đặc biệt. - Stronghold và
hệ thống 16 Ender Eyes. - Khảo cổ, Pottery Sherds, Armor Trims. - Đĩa
nhạc và các vật phẩm khám phá. - Những khu vực có cảnh quan hoặc câu
chuyện riêng.

Nguyên tắc: - Khuyến khích khám phá bằng phần thưởng và thành tựu. -
Không biến tất cả địa điểm thành điểm bắt buộc phải ghé qua. - Người
chơi có thể khám phá theo tốc độ của riêng mình. - Không phải mọi khám
phá đều cần dẫn đến một trận Boss.

## 3.5. Collection --- Sưu tầm và hoàn thành bộ sưu tập

Collection có thể giao thoa với các nhánh còn lại nhưng vẫn có mục tiêu
riêng: - Sưu tầm món ăn. - Sưu tầm cá. - Sưu tầm đĩa nhạc. - Sưu tầm cổ
vật và Curios. - Sưu tầm phần thưởng Boss. - Hoàn thành advancement và
các bộ sưu tập cá nhân.

Nguyên tắc: - Bộ sưu tập là mục tiêu tự chọn. - Không yêu cầu hoàn thành
mọi bộ sưu tập để mở khóa nội dung chính. - Ưu tiên phần thưởng mang
tính ghi nhận, trưng bày và thành tựu. - Không biến mọi vật phẩm sưu tầm
thành trang bị bắt buộc.

------------------------------------------------------------------------

# 4. Mối quan hệ giữa các nhánh

## 4.1. Giao thoa tùy chọn, không khóa chéo

  -----------------------------------------------------------------------
  Từ nhánh                Có thể hỗ trợ           Không được trở thành
  ----------------------- ----------------------- -----------------------
  Lifestyle               Nguyên liệu, món ăn,    Điều kiện bắt buộc để
                          hoạt động sinh tồn      đánh Boss

  Fishing                 Nguyên liệu, món ăn, bộ Yêu cầu câu đủ cá để mở
                          sưu tập, hiệu ứng theo  tiến trình chính
                          thiết kế gốc            

  Exploration             Tài nguyên, vật phẩm    Checklist bắt buộc toàn
                          khám phá, Stronghold và bản đồ
                          bí mật                  

  Collection              Advancement, danh hiệu, Điều kiện phải hoàn
                          trưng bày               thành mọi bộ sưu tập

  Combat                  Boss rewards, trang bị  Nguồn duy nhất tạo ra
                          và vật phẩm đặc biệt    tiến trình có ý nghĩa
  -----------------------------------------------------------------------

## 4.2. Ví dụ về hai hành trình hợp lệ

### Hành trình A --- Người chơi thích chiến đấu

1.  Sinh tồn và chuẩn bị trang bị.
2.  Khám phá khu vực có Boss.
3.  Đánh Dungeon và Boss.
4.  Thu thập vũ khí, Curios và phần thưởng.
5.  Tiến tới các thử thách khó hơn.

Người chơi này không cần hoàn thành 200+ món ăn hoặc câu đủ 28 loài cá.

### Hành trình B --- Người chơi thích sinh hoạt

1.  Tạo nơi ở và khu nông trại.
2.  Trồng trọt, thu hoạch nguyên liệu.
3.  Khám phá công thức và chế biến món ăn bằng Crop & Kettle.
4.  Câu cá ở các khu vực phù hợp.
5.  Hoàn thành SOL nếu muốn.
6.  Trang trí nhà, trưng bày bộ sưu tập và khám phá thế giới.

Người chơi này không cần săn Boss liên tục để có mục tiêu chơi lâu dài.

### Hành trình C --- Người chơi thích khám phá và sưu tầm

1.  Khám phá biome và công trình.
2.  Tìm vật phẩm hiếm, đĩa nhạc và cổ vật.
3.  Khảo cổ và hoàn thành các advancement.
4.  Câu cá và tìm các loài cá đặc biệt.
5.  Tự quyết định có tham gia Boss hay không.

------------------------------------------------------------------------

# 5. Điều chỉnh các nhận xét gameplay V2 trước đây

  -----------------------------------------------------------------------
  Nhận xét trong V2                   Điều chỉnh trong V2.1
  ----------------------------------- -----------------------------------
  Ẩm thực có nguy cơ trở thành        Không cần loại bỏ checklist gốc.
  checklist                           Đây là mục tiêu dài hạn dành cho
                                      người thích sưu tầm và ẩm thực.

  SOL có thể khiến người chơi bắt     Giữ SOL như tiến trình tùy chọn;
  buộc ăn 40 món                      không khóa Boss sau mốc SOL.

  Câu cá cần có thêm gameplay ngoài   Không mặc định phải thêm cơ chế. Hệ
  VFX và Luck                         thống câu cá có thể giữ vai trò thư
                                      giãn và sưu tầm.

  Cá có buff cần trở thành một phần   Giữ hiệu ứng theo thiết kế hiện có;
  build chiến đấu                     chỉ cân bằng nếu phát sinh vấn đề
                                      thực tế.

  Cần liên kết Boss, đồ ăn, câu cá và Chỉ liên kết khi tự nhiên và hữu
  tiến trình                          ích; không ép tất cả hệ thống phụ
                                      thuộc lẫn nhau.

  Phần thưởng Lifestyle cần có tác    Có thể thưởng bằng thành tựu, danh
  dụng chiến đấu                      hiệu, vật phẩm trưng bày và giá trị
                                      sưu tầm.
  -----------------------------------------------------------------------

Các nhận xét về Boss, party scaling, loot contribution, Curios và cân
bằng trang bị vẫn có thể tiếp tục được kiểm tra độc lập. Việc thay đổi
triết lý Lifestyle không đồng nghĩa bỏ qua cân bằng Combat.

------------------------------------------------------------------------

# 6. Nguyên tắc cân bằng và bảo vệ trải nghiệm đa nhánh

## 6.1. Không tạo lợi thế bắt buộc từ hoạt động phụ

Nếu một hoạt động Lifestyle có phần thưởng tăng sức mạnh: - Phần thưởng
cần được cân bằng với mức đầu tư. - Không để người chơi bỏ qua toàn bộ
Combat progression chỉ bằng cách tích lũy buff từ hoạt động phụ. - Không
khiến người chơi Combat cảm thấy bắt buộc phải làm nông hoặc câu cá mới
có thể tham gia Boss. - Không khiến người chơi Lifestyle bị ép tham gia
Boss để hoàn thiện trải nghiệm của họ.

## 6.2. Không thêm hệ thống mới khi hệ thống gốc đã đủ

Đối với Crop & Kettle: - Không tự thêm cấp độ nấu ăn. - Không tự thêm
cây kỹ năng đầu bếp. - Không tự thêm hàng loạt buff cho từng món. -
Không thay đổi công thức gốc chỉ để tạo liên kết với Boss. - Không mở
rộng SOL sang toàn bộ 200+ món nếu chưa có quyết định riêng.

Đối với Fishing: - Không bắt buộc thêm minigame hoặc cơ chế phức tạp chỉ
để chứng minh câu cá có gameplay. - Không ghi đè hệ thống câu cá gốc của
Stellarity. - Không biến toàn bộ cá thành vật phẩm chiến đấu.

## 6.3. Tôn trọng tốc độ của người chơi

-   Không yêu cầu người chơi hoàn thành tất cả nhánh trong một khoảng
    thời gian.
-   Không tạo áp lực phải chạy theo người chơi khác.
-   Không đặt các phần thưởng sưu tầm tùy chọn sau những cổng tiến trình
    chiến đấu bắt buộc.
-   Cho phép người chơi quay lại các hoạt động thư giãn bất cứ lúc nào.

------------------------------------------------------------------------

# 7. Tiêu chí kiểm thử Gameplay V2.1

Bản thiết kế chỉ được xem là đạt khi đáp ứng các tiêu chí sau:

### Combat

-   [ ] Người chơi có thể tiếp cận tiến trình Boss mà không cần hoàn
    thành toàn bộ nội dung ẩm thực.
-   [ ] Cân bằng Boss được kiểm thử độc lập với các nhánh Lifestyle.
-   [ ] Phần thưởng Boss không làm các hoạt động khác mất giá trị.

### Lifestyle

-   [ ] Crop & Kettle giữ nguyên cơ chế gốc.
-   [ ] Các công thức và món ăn hiện có hoạt động đúng.
-   [ ] Người chơi có thể tập trung vào nông nghiệp và ẩm thực mà không
    phải săn Boss.
-   [ ] SOL hoạt động đúng phạm vi 40 món theo tài liệu.

### Fishing

-   [ ] Câu cá Overworld, Nether và The End hoạt động đúng.
-   [ ] Các hệ thống gốc không bị ghi đè ngoài thiết kế.
-   [ ] Người chơi có thể câu cá và sưu tầm mà không cần tham gia
    Combat.

### Exploration & Collection

-   [ ] Các advancement và mục tiêu sưu tầm có thể hoàn thành theo tốc
    độ riêng.
-   [ ] Không có bộ sưu tập tùy chọn nào vô tình khóa tiến trình chính.
-   [ ] Người chơi có thể nhận được giá trị từ khám phá và sưu tầm ngoài
    chỉ số chiến đấu.

### Trải nghiệm tổng thể

-   [ ] Có thể chơi server theo phong cách Combat-focused.
-   [ ] Có thể chơi server theo phong cách Lifestyle-focused.
-   [ ] Có thể chơi server theo phong cách
    Exploration/Collection-focused.
-   [ ] Người chơi có thể chuyển đổi giữa các phong cách mà không phải
    bắt đầu lại.

------------------------------------------------------------------------

# 8. Thứ tự ưu tiên triển khai

  -----------------------------------------------------------------------
  Ưu tiên                 Công việc               Phân loại
  ----------------------- ----------------------- -----------------------
  P0                      Giữ nguyên Crop &       Bảo toàn hệ thống
                          Kettle và các cơ chế    
                          gốc                     

  P0                      Đảm bảo Lifestyle không Thiết kế progression
                          khóa tiến trình Boss    

  P0                      Đảm bảo Combat không    Thiết kế progression
                          bắt buộc hoàn thành ẩm  
                          thực/câu cá             

  P1                      Rà soát advancement để  UX/Quest
                          phân biệt mục tiêu      
                          chính và mục tiêu sưu   
                          tầm                     

  P1                      Kiểm tra phần thưởng    Balance
                          các nhánh có tạo lợi    
                          thế bắt buộc hay không  

  P2                      Bổ sung cách trưng bày  Collection/UX
                          thành tựu và bộ sưu tập 
                          nếu cần                 
  -----------------------------------------------------------------------

Không cần triển khai thêm hệ thống buff ẩm thực, cấp độ đầu bếp hoặc
minigame câu cá mới trong phạm vi bản cập nhật này.

------------------------------------------------------------------------

# 9. Quy tắc quản lý thay đổi

Mọi thay đổi sau này cần được ghi trạng thái rõ ràng:

-   `PROPOSED`: Đề xuất.
-   `APPROVED`: Đã chấp thuận thiết kế.
-   `IMPLEMENTING`: Đang triển khai.
-   `IMPLEMENTED`: Đã triển khai.
-   `TESTING`: Đang kiểm thử.
-   `TESTED`: Đã kiểm thử đạt.
-   `REJECTED`: Không áp dụng.

Không ghi một đề xuất thiết kế thành tính năng đã triển khai nếu chưa có
xác nhận thực tế.

------------------------------------------------------------------------

# 10. Kết luận

Trip Monogatari cần giữ được hai nhịp chơi cùng tồn tại:

-   Nhịp nhanh và thử thách của chiến đấu, săn Boss, Dungeon và chinh
    phục các chiều không gian.
-   Nhịp chậm và thư giãn của nông nghiệp, ẩm thực, câu cá, xây dựng,
    khám phá và sưu tầm.

Không có nhánh nào phải trở thành công cụ phục vụ nhánh còn lại. Chúng
có thể bổ trợ nhau, nhưng mỗi nhánh cần có giá trị riêng.

**Một người chơi đăng nhập để săn Boss. Một người khác đăng nhập để chăm
nông trại và câu cá. Cả hai đều đang chơi Trip Monogatari đúng cách.**

Đó là định hướng gameplay đa nhánh mà V2.1 cần bảo vệ.
