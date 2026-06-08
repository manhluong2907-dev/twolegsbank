import pygame
import sys
import random

# ==========================================
# 1. CẤU HÌNH CÁC HẰNG SỐ (Khởi tạo ban đầu)
# ==========================================
# Gợi ý: Định nghĩa SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE
# Định nghĩa các hằng số màu sắc hệ RGB (Màu nền, màu rắn, màu mồi)
height = 600
width = 600
grid_size = 20

color_back = (255,182,193)
color_head = (255, 51, 51)
color_snake = (57,255,20)
color_food = (220,20,60)

# ==========================================
# 2. KHỞI TẠO CÁC BIẾN TOÀN CỤC (Trạng thái game)
# ==========================================
# Gợi ý: 
# - Danh sách chứa các tọa độ của thân rắn (Rắn bắt đầu với bao nhiêu đốt?)
# - Hướng di chuyển hiện tại của rắn (Mặc định đi hướng nào?)
# - Tọa độ của quả mồi (x, y)
# - Biến lưu điểm số
# - Biến trạng thái check xem đã thua game chưa (True/False)
snake = [(300, 300), (280, 300), (260, 300)] 
snake_dir = "RIGHT" # Hướng đi ban đầu: RIGHT, LEFT, UP, DOWN
food_pos = (0, 0)
score = 0
game_over = False

# ==========================================
# 3. CÁC HÀM CHỨC NĂNG THỦ TỤC
# ==========================================

def tao_moi():
    """
    Nhiệm vụ: Sinh ngẫu nhiên một tọa độ (x, y) mới trên lưới cho quả mồi.
    Điều kiện: Tọa độ này không được trùng vào thân con rắn.
    """
    global food_pos
    random.seed()
    # Viết logic vòng lặp sinh tọa độ ngẫu nhiên dựa trên GRID_SIZE ở đây...
    while True:
        y = random.randint(0 ,(height // grid_size)-1) * grid_size
        x = random.randint(0 ,(width // grid_size)-1) * grid_size
        if (x,y) not in snake:
            food_pos = (x,y)
            break
def xu_ly_su_kien():
    """
    Nhiệm vụ: Bắt các sự kiện từ bàn phím của người chơi.
    Điều kiện: Thay đổi hướng đi của rắn (UP, DOWN, LEFT, RIGHT).
    Lưu ý: Không cho phép rắn tự quay đầu 180 độ (Ví dụ: đang đi RIGHT thì không được bấm LEFT).
    """
    global snake_dir, running
    # Viết vòng lặp duyệt pygame.event.get() ở đây...
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_SPACE:
                    reset_game()
            else:
                if event.key == pygame.K_UP and snake_dir != "DOWN":
                    snake_dir = "UP"
                if event.key == pygame.K_DOWN and snake_dir != "UP":
                    snake_dir = "DOWN"
                if event.key == pygame.K_RIGHT and snake_dir != "LEFT":
                    snake_dir = "RIGHT"
                if event.key == pygame.K_LEFT and snake_dir != "RIGHT":
                    snake_dir = "LEFT"

def cap_nhat_logic():
    """
    Nhiệm vụ: Tính toán tất cả logic chuyển động của game sau mỗi khung hình.
    Các bước cần làm:
    1. Tính tọa độ của cái đầu mới dựa vào đầu cũ và hướng đi hiện tại.
    2. Kiểm tra xem đầu mới có đâm vào tường hoặc tự cắn vào thân mình không -> Nếu có thì set game_over = True.
    3. Thêm đầu mới này vào danh sách thân rắn.
    4. Kiểm tra xem đầu mới có trùng vị trí quả mồi không:
       - Nếu TRÙNG: Tăng điểm, gọi hàm tao_moi() để sinh mồi mới.
       - Nếu KHÔNG TRÙNG: Xóa (pop) đốt cuối cùng của đuôi rắn đi để giữ nguyên độ dài khi di chuyển.
    """
    global game_over, score
    # Viết logic cập nhật mảng tọa độ rắn và va chạm ở đây...
    if game_over:
        return
    head_x, head_y = snake[0]

    if snake_dir == "UP":
        head_y -= grid_size
    elif snake_dir == "DOWN":
        head_y += grid_size
    elif snake_dir == "LEFT":
        head_x -= grid_size
    elif snake_dir == "RIGHT":
        head_x += grid_size
    
    new_head = (head_x, head_y)

    if head_x < 0 or head_x >= width or head_y < 0 or head_y >= height:
        game_over = True
        return
    if new_head in snake:
        game_over = True
        return
    
    snake.insert(0, new_head)

    if new_head == food_pos:
        score += 10
        tao_moi()
        pygame.display.set_caption(f"Rắn săn mồi - Điểm {score}")
    else: 
        snake.pop()
def ve_do_hoa(screen):
    """
    Nhiệm vụ: Vẽ toàn bộ giao diện game lên màn hình.
    Các bước cần làm:
    1. Tô màu nền để xóa đi các hình vẽ của khung hình cũ (screen.fill).
    2. Duyệt qua danh sách thân rắn để vẽ từng đốt (pygame.draw.rect).
    3. Vẽ quả mồi lên màn hình.
    4. Nếu game_over == True, vẽ chữ hoặc thông báo thua cuộc.
    5. Cập nhật màn hình thật bằng lệnh pygame.display.flip().
    """
    # Viết các lệnh draw và flip ở đây...
    screen.fill(color_back)
    pygame.draw.rect(screen, color_food, (food_pos[0], food_pos[1], grid_size-2, grid_size-2))

    for i in range(len(snake)):
        if i == 0:
            pygame.draw.rect(screen, color_head, (snake[i][0], snake[i][1], grid_size-2,grid_size-2))
        else:
            pygame.draw.rect(screen, color_snake, (snake[i][0], snake[i][1], grid_size-2,grid_size-2))
    if game_over:
        pygame.display.set_caption(f"Thua cuộc! Điểm của bạn: {score}")
    
    pygame.display.flip()

def reset_game():
    global snake, snake_dir, score, game_over
    snake = [(300, 300), (280, 300), (260, 300)] 
    snake_dir = "RIGHT" 
    score = 0
    game_over = False
    pygame.display.set_caption("Rắn săn mồi")
    tao_moi() # Sinh lại quả mồi mới ở vị trí mới
# ==========================================
# 4. LUỒNG CHẠY CHÍNH (MAIN PROGRAM)
# ==========================================
# Bước 1: Khởi tạo pygame (pygame.init(), đặt caption, tạo bộ đếm clock)
pygame.init()
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Rắn săn mồi")
clock = pygame.time.Clock()
# Bước 2: Gọi hàm tao_moi() lần đầu tiên để có mồi sẵn trên màn hình
tao_moi()

# Bước 3: Vòng lặp game chính (While running)
running = True
while running:
    
    # 1. Gọi thủ tục xử lý nút bấm
    xu_ly_su_kien()

    # 2. Nếu chưa thua, gọi thủ tục cập nhật logic di chuyển/va chạm
    if not game_over:
        cap_nhat_logic()
        
    # 3. Gọi thủ tục vẽ đồ họa
    ve_do_hoa(screen)
    
    # 4. Kiểm soát tốc độ game (clock.tick) bằng số FPS phù hợp với game rắn (khoảng 10-12 FPS)
    clock.tick(10)

# Bước 4: Giải phóng bộ nhớ và tắt chương trình khi thoát vòng lặp
pygame.quit()
sys.exit()