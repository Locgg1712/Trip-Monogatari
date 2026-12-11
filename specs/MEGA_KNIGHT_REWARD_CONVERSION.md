# MEGA KNIGHT REWARD CONVERSION

## Chuyển đổi phần thưởng Mega Knight: Giáp Vai Hắc Kỵ Sĩ → Bao Tay Thiết Kỵ

**Dự án:** Trip Monogatari\
**Minecraft:** Paper 26.3\
**Module liên quan:** TripMonogatariCore · Trip Curios · Boss Loot · Bàn
Tế Rèn\
**Trạng thái:** **`IMPLEMENTED`** *(đã triển khai đầy đủ trong `TripMonogatariCore`, RP, DropTable, Wiki & docs; chờ compile JDK 25 & `TESTING` trên Paper 26.3 — xem [`../STATUS.md`](../STATUS.md))*.

------------------------------------------------------------------------

## 1. Mục tiêu thay đổi

Thay phần thưởng trang bị giáp ngực cũ của Mega Knight bằng một cổ vật
Curios thuộc ô `Hands`. Vật phẩm mới chuyển trọng tâm từ tăng chỉ số
phòng thủ thụ động sang lối chơi **chịu đòn, tích lực và phản công**.

-   **Xóa khỏi danh mục phần thưởng Mega Knight:** Giáp Vai Hắc Kỵ Sĩ.
-   **Thêm vào danh mục phần thưởng Mega Knight:** Bao Tay Thiết Kỵ.
-   Không giữ đồng thời hai vật phẩm trong loot table nếu mục tiêu là
    thay thế hoàn toàn.
-   Không thay đổi bộ chỉ số, kỹ năng hoặc độ khó của Mega Knight trong
    lần chuyển đổi này.

## 2. Đối chiếu trước và sau

  --------------------------------------------------------------------------------
  Thuộc tính              Thiết kế cũ               Thiết kế mới
  ----------------------- ------------------------- ------------------------------
  Tên                     Giáp Vai Hắc Kỵ Sĩ        Bao Tay Thiết Kỵ

  ID                      `megaknight_fuse_blade`   `ironclad_counter_gauntlets`

  Boss nguồn              Mega Knight               Mega Knight

  Vật phẩm nền            Diamond Chestplate        Vật phẩm nền tương thích
                                                    Curios Hands, chốt khi triển
                                                    khai

  Vị trí trang bị         Áo giáp ngực              `Hands`

  Vai trò                 Giáp nặng, chống chịu     Phản công

  Tỉ lệ rơi đề xuất       25%                       25%

  Hiệu ứng chính          +8 Giáp, +2 Độ Cứng, +15% Tích Chấn Lực khi nhận đòn; đủ
                          Kháng Đẩy Lùi, đổi lại    3 tầng thì đòn cận chiến kế
                          -5% Tốc Chạy              tiếp phát sóng phản chấn
  --------------------------------------------------------------------------------

> **Lưu ý:** Tên và ID mới là định danh đề xuất cho bản chuyển đổi.
> Không tái sử dụng ID cũ cho vật phẩm mới vì sẽ gây nhầm lẫn dữ liệu,
> recipe và lưu trữ.

## 3. Thiết kế vật phẩm mới

### Bao Tay Thiết Kỵ

  Thuộc tính    Giá trị
  ------------- ---------------------------------------------------
  ID            `ironclad_counter_gauntlets`
  Tier          T2
  Boss nguồn    Mega Knight
  Slot          `Hands`
  Vai trò       Phản công
  Tỉ lệ rơi     25%
  VFX chủ đạo   Rune xanh thép, tia điện xanh lam, sóng chấn động

### Nội tại: Thiết Giáp Tích Chấn

-   Khi người chơi nhận sát thương hợp lệ từ kẻ địch, nhận 1 tầng **Chấn
    Lực**.
-   Tối đa 3 tầng.
-   Mỗi tầng tồn tại 10 giây. Nhận tầng mới làm mới thời gian của tầng
    tương ứng hoặc bộ đếm, tùy cách triển khai được chốt.
-   Cùng một nguồn sát thương chỉ được cấp tối đa 1 tầng trong mỗi 1,5
    giây.
-   Khi đạt 3 tầng, vật phẩm chuyển sang trạng thái **Sẵn Sàng Phản
    Công**.
-   Đòn đánh cận chiến tiếp theo của người chơi kích hoạt phản công và
    tiêu thụ toàn bộ tầng.

### Kích hoạt: Phản Chấn Thiết Kỵ

Khi đánh cận chiến trúng mục tiêu trong trạng thái đủ 3 tầng:

1.  Mục tiêu chính nhận thêm **3.0 sát thương phép**.
2.  Tạo sóng phản chấn bán kính **3 block** quanh mục tiêu chính.
3.  Tối đa 3 mục tiêu phụ trong vùng chịu **2.0 sát thương phép**.
4.  Mục tiêu phụ bị đẩy lùi nhẹ.
5.  Tiêu thụ toàn bộ 3 tầng Chấn Lực.
6.  Bắt đầu hồi chiêu **10 giây**.

Phản chấn không được gây choáng, khóa kỹ năng hoặc ngắt phase Boss.

### Giới hạn kích hoạt

**Được tính là nguồn tích Chấn Lực:** - Đòn cận chiến của quái. - Đạn
hoặc projectile của quái nếu xác định được nguồn gây sát thương. - Kỹ
năng Boss nếu xác định được Boss là nguồn gây sát thương.

**Không được tính:** - Sát thương môi trường. - Lửa, độc hoặc sát thương
theo thời gian. - Rơi, chết đuối và tự gây sát thương. - Sát thương từ
người chơi khác. - Các nguồn không xác định được thực thể gây sát
thương.

**Điều kiện phản công:** - Chỉ đòn đánh cận chiến của người chơi mới
kích hoạt. - Không kích hoạt bằng cung, nỏ, đinh ba ném hoặc sát thương
theo thời gian. - Không được kích hoạt đệ quy từ chính sát thương phản
chấn. - Sát thương lên Boss vẫn được phép, nhưng không có hiệu ứng
choáng hoặc gián đoạn kỹ năng.

## 4. Vòng lặp gameplay

``` text
Chưa tích lực
    ↓ Nhận một đòn hợp lệ
Chấn Lực 1/3
    ↓ Nhận thêm đòn hợp lệ
Chấn Lực 2/3
    ↓ Nhận thêm đòn hợp lệ
Chấn Lực 3/3
    ↓ Đòn cận chiến kế tiếp trúng mục tiêu
Phản Chấn Thiết Kỵ
    ↓ Tiêu thụ tầng và bắt đầu hồi chiêu
Hồi chiêu 10 giây
    ↓
Có thể tích lực lại
```

Mục đích là tạo nhịp chiến đấu có rủi ro và phần thưởng: người chơi phải
chịu được các đòn đánh để tích lực, sau đó chủ động áp sát và tung đòn
phản công.

## 5. Hiển thị trạng thái và hiệu ứng

  Trạng thái   Hiển thị đề xuất
  ------------ ---------------------------------------------------
  0/3          Găng tay tối, không có rune sáng
  1/3          Một rune xanh thép sáng
  2/3          Hai rune sáng, tia điện nhỏ
  3/3          Ba rune sáng, âm thanh nạp lực và hạt điện rõ hơn
  Kích hoạt    Sóng chấn động lan từ mục tiêu chính
  Hồi chiêu    Rune tắt dần hoặc chuyển sang màu xám

Không bắt buộc dùng ActionBar nếu giao diện Curios hiện tại đã có cách
hiển thị trạng thái. Tránh spam âm thanh và hạt khi người chơi liên tục
nhận sát thương.

## 6. Quy tắc cân bằng

-   Không cộng thêm Giáp, Độ Cứng Giáp hoặc Sát Thương thường trực.
-   Không thêm chỉ số trực tiếp để tránh cộng dồn vượt trần Curios.
-   Sát thương phản công có giới hạn mục tiêu và hồi chiêu rõ ràng.
-   Không làm gián đoạn kỹ năng hoặc phase của Boss.
-   Hiệu quả phụ thuộc vào việc người chơi chịu đòn và phản công đúng
    nhịp, không phải buff phòng thủ miễn phí.
-   Giữ vật phẩm ở Tier 2, tương ứng nguồn rơi Mega Knight.

## 7. Yêu cầu triển khai kỹ thuật

### TripMonogatariCore

-   Đăng ký item ID `ironclad_counter_gauntlets`.
-   Kiểm tra người chơi đang trang bị item trong Curios slot `Hands`.
-   Lưu trạng thái Chấn Lực theo UUID người chơi.
-   Theo dõi số tầng, thời điểm hết hạn và thời điểm hồi chiêu.
-   Chỉ xử lý sát thương có nguồn hợp lệ.
-   Chỉ xử lý đòn cận chiến của người chơi khi kích hoạt phản công.
-   Chặn sát thương phản chấn tự kích hoạt lại chính nó.
-   Xóa hoặc đặt lại trạng thái phù hợp khi tháo vật phẩm, chết, logout
    hoặc đổi thế giới.
-   Không để trạng thái cũ tồn tại khi người chơi chuyển vật phẩm sang
    người khác.

### Tương thích hệ thống

-   **Curios:** đăng ký đúng slot `Hands`, không dùng slot áo giáp.
-   **Boss Loot:** thay reward cũ bằng reward mới, giữ tỉ lệ rơi 25%.
-   **Bàn Tế Rèn:** thay vật phẩm nền Diamond Chestplate bằng nền tương
    thích Curios Hands. Vật phẩm nền cụ thể cần được xác nhận trong cấu
    hình recipe.
-   **Lưu trữ:** dùng ID mới; xử lý vật phẩm ID cũ theo chính sách
    migration ở mục 8.
-   **VFX:** có thể dùng MythicMobs hoặc hệ thống hiệu ứng hiện có để
    phát rune, tia điện và sóng chấn động. Logic tích tầng và hồi chiêu
    thuộc TripMonogatariCore.

## 8. Migration và dữ liệu cũ

Khi cập nhật server đang có người chơi:

1.  Xóa `megaknight_fuse_blade` khỏi loot table và danh mục vật phẩm
    mới.
2.  Thêm `ironclad_counter_gauntlets` vào loot table Mega Knight với tỉ
    lệ 25%.
3.  Không tự động biến mọi Diamond Chestplate hoặc mọi vật phẩm cũ thành
    Bao Tay Thiết Kỵ.
4.  Nếu server đã phát hành item cũ, cần chọn một chính sách rõ ràng:
    -   **Thu hồi:** đổi item cũ thành vật phẩm bù hoặc nguyên liệu.
    -   **Giữ legacy:** item cũ vẫn tồn tại nhưng không còn rơi mới.
    -   **Đổi trực tiếp:** chỉ chuyển các item có đúng custom ID cũ sang
        item mới.
5.  Ghi nhận lựa chọn migration trước khi phát hành để tránh mất vật
    phẩm của người chơi.

**Khuyến nghị:** dùng phương án giữ legacy hoặc đổi trực tiếp theo đúng
custom ID. Không chuyển đổi dựa trên vật phẩm nền Diamond Chestplate vì
có thể ảnh hưởng giáp thông thường của người chơi.

## 9. Danh sách file và khu vực cần đồng bộ

  -------------------------------------------------------------------------
  Khu vực                               Thay đổi
  ------------------------------------- -----------------------------------
  `VU_KHI_VA_CO_VAT_STEP5.md`           Xóa dòng Giáp Vai Hắc Kỵ Sĩ, thêm
                                        Bao Tay Thiết Kỵ trong nhóm Curios
                                        Hands

  `HE_THONG_20_BOSS_STEP4.md`           Đổi phần thưởng Mega Knight từ Giáp
                                        Vai Hắc Kỵ Sĩ sang Bao Tay Thiết Kỵ

  `LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md`   Cập nhật mô tả phần thưởng và lộ
                                        trình săn Mega Knight

  Loot table Mega Knight                Thay item ID cũ bằng ID mới, giữ tỉ
                                        lệ 25%

  Curios registry/config                Đăng ký
                                        `ironclad_counter_gauntlets` ở slot
                                        `Hands`

  Recipe/Bàn Tế Rèn                     Thay nền Diamond Chestplate bằng
                                        nền tương thích Curios Hands

  Model/Resource Pack                   Thêm model, texture và icon găng
                                        tay; ngừng tham chiếu model cũ nếu
                                        không giữ legacy

  Chronicle/Wiki                        Cập nhật tên, vai trò, cách nhận và
                                        cơ chế vật phẩm
  -------------------------------------------------------------------------

## 10. Tiêu chí nghiệm thu

-   [ ] Bao Tay Thiết Kỵ xuất hiện đúng trong slot `Hands`.
-   [ ] Không thể trang bị vật phẩm vào ô áo giáp ngực.
-   [ ] Chỉ nguồn sát thương hợp lệ mới cộng Chấn Lực.
-   [ ] Chấn Lực không vượt quá 3 tầng.
-   [ ] Tầng hết hạn đúng thời gian đã cấu hình.
-   [ ] Đạt 3 tầng và đánh cận chiến sẽ kích hoạt phản công.
-   [ ] Phản công gây đúng sát thương, bán kính và giới hạn mục tiêu.
-   [ ] Hồi chiêu 10 giây hoạt động chính xác.
-   [ ] Không kích hoạt bằng projectile của người chơi hoặc sát thương
    theo thời gian.
-   [ ] Không tự kích hoạt lặp từ sát thương phản chấn.
-   [ ] Không làm choáng hoặc ngắt kỹ năng Boss.
-   [ ] Tháo vật phẩm, chết, logout và đổi thế giới không để lại trạng
    thái lỗi.
-   [ ] Loot table Mega Knight không còn phát item cũ nếu đã chọn thay
    thế hoàn toàn.
-   [ ] Các trang tài liệu, recipe, model và wiki dùng cùng tên và ID
    mới.

------------------------------------------------------------------------

## 11. Tóm tắt quyết định

**Mega Knight không còn rơi Giáp Vai Hắc Kỵ Sĩ dạng giáp ngực.** Phần
thưởng này được chuyển thành **Bao Tay Thiết Kỵ**, một Curios `Hands`
Tier 2 thiên về **Phản công**.

-   ID mới: `ironclad_counter_gauntlets`
-   Tỉ lệ rơi: 25%
-   Cơ chế: nhận đòn hợp lệ để tích 3 tầng Chấn Lực, sau đó đòn cận
    chiến kế tiếp phát sóng phản chấn.
-   Hồi chiêu: 10 giây.
-   Không cộng Giáp hoặc sát thương thường trực.
-   Các chỉ số Boss Mega Knight được giữ nguyên.
