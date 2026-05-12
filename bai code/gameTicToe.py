from typing import List, Tuple


def create_board(size: int = 3) -> List[List[str]]:
    """
    Tạo mới một bàn cờ Tic Tac Toe rỗng.

    Mỗi ô trên bàn được biểu diễn bằng chuỗi rỗng "" (hoặc ký tự khoảng trắng),
    chưa có người chơi nào đánh dấu.

    Args:
        size: Kích thước của bàn cờ (mặc định là 3 cho Tic Tac Toe 3x3).

    Returns:
        Một danh sách 2 chiều (list of lists) biểu diễn bàn cờ.
        Ví dụ với size = 3:
            [
                ["", "", ""],
                ["", "", ""],
                ["", "", ""],
            ]

    Raises:
        ValueError: Nếu size < 3.
    """
    if size < 3: 
        raise ValueError(f"Kich thuoc ban co phai >=3. Ban da nhap{size}")
    return [[''for _ in range(size)] for _ in range(size)] #List comprehension tạo danh sách bằng biểu thức
        

def print_board(board: List[List[str]]) -> None:
    """
    In bàn cờ hiện tại ra console dưới dạng lưới dễ nhìn.

    - Ký hiệu người chơi: thường là "X" và "O".
    - Các ô trống có thể in là dấu chấm "." hoặc khoảng trắng.
    - Có thể in kèm số hàng, số cột để người chơi dễ nhập tọa độ.

    Args:
        board: Bàn cờ cần in, là list 2 chiều các chuỗi.

    Returns:
        None. Hàm chỉ có tác dụng in ra console.

    Side Effects:
        In text ra stdout (console).
    """
    size = len(board) 

    print("   ", end="") 
    for col in range(size):
        print(f" {col}  ", end="") 
    print() 
    print("  " + "+---" * size + "+")

    for row in range(size):
        print(f"{row} |", end="")

        for col in range(size):
            cell_value = board[row][col]
        
            display = cell_value if cell_value else " "
            print(f" {display} |", end="")
        print() 
        print("  " + "+---" * size + "+")




def is_valid_move(board: List[List[str]], row: int, col: int) -> bool:
    """
    Kiểm tra một nước đi (row, col) có hợp lệ hay không.

    Điều kiện hợp lệ:
    - (row, col) nằm trong phạm vi bàn cờ.
    - Ô tại (row, col) đang còn trống (chưa có "X" hay "O").

    Args:
        board: Bàn cờ hiện tại.
        row: Chỉ số hàng mà người chơi muốn đánh (0-based index).
        col: Chỉ số cột mà người chơi muốn đánh (0-based index).

    Returns:
        True nếu nước đi hợp lệ, False nếu không hợp lệ.
    """
    size = len(board) #xét độ dài của board
    if row >= size or col >= size: 
        return False
    if board[row][col] != "":
        return False
    return True


def make_move(board: List[List[str]], row: int, col: int, player: str) -> None:
    """
    Thực hiện một nước đi cho người chơi trên bàn cờ.

    Hàm giả định rằng nước đi đã được kiểm tra hợp lệ (ví dụ bằng is_valid_move).
    Hàm sẽ gán ký hiệu của người chơi (ví dụ "X" hoặc "O") vào ô tương ứng.

    Args:
        board: Bàn cờ hiện tại, sẽ bị thay đổi tại chỗ (in-place).
        row: Chỉ số hàng (0-based index) nơi người chơi muốn đánh.
        col: Chỉ số cột (0-based index) nơi người chơi muốn đánh.
        player: Ký hiệu của người chơi, thường là "X" hoặc "O".

    Returns:
        None. Bàn cờ đầu vào sẽ được cập nhật trực tiếp.

    Raises:
        ValueError: Nếu nước đi không hợp lệ (ô đã có người đánh hoặc ngoài phạm vi).
    """
    if not is_valid_move(board, row, col): #thêm board để có xét trong bảng
        raise ValueError("Nuóc đi không hợp lệ")
    board[row][col] = player

def check_winner(board: List[List[str]], player: str) -> bool:
    """
    Kiểm tra xem người chơi cho trước đã thắng hay chưa.

    Người chơi được coi là thắng nếu:
    - Có 3 ký hiệu của người đó liên tiếp trên cùng một hàng, hoặc
    - Có 3 ký hiệu của người đó liên tiếp trên cùng một cột, hoặc
    - Có 3 ký hiệu của người đó trên một trong hai đường chéo chính.

    Args:
        board: Bàn cờ hiện tại.
        player: Ký hiệu người chơi cần kiểm tra, ví dụ "X" hoặc "O".

    Returns:
        True nếu người chơi đã thắng, ngược lại False.
    """
    size = len(board)
    
    #kiểm tra hàng ngang
    for col in range(size):
        if all(board[row][col] == player for row in range(size)):
            return True
    #kiểm tra hàng dọc
    for row in range(size):
        if all(board[row][col] == player for col in range(size)):
            return True
    #kiểm tra đường chéo chính
    if all(board[i][i] == player for i in range(size)):
        return True
    #kiểm tra đường chéo phụ
    if all(board[i][size-i-1] == player for i in range(size)):
        return True
    return False


def check_draw(board: List[List[str]]) -> bool:
    """
    Kiểm tra xem ván đấu đã hòa hay chưa.

    Luật hòa cơ bản:
    - Không còn ô trống nào trên bàn cờ.
    - Không có người chơi nào thắng (không có 3 ký hiệu liên tiếp theo hàng/cột/chéo).

    Args:
        board: Bàn cờ hiện tại.

    Returns:
        True nếu ván đấu hòa, False nếu chưa hòa (vẫn còn nước đi hoặc vừa có người thắng).
    """
    #kiểm tra còn ô trống không
    for row in board:
        for cell in row:
            if cell == "":
                return False
    #nếu không sẽ đúng
    return True



def switch_player(current_player: str) -> str:
    """
    Đổi lượt người chơi.

    Thường dùng khi có đúng 2 người chơi ký hiệu "X" và "O".
    Nếu current_player là "X" thì trả về "O", ngược lại trả về "X".

    Args:
        current_player: Ký hiệu người chơi hiện tại.

    Returns:
        Ký hiệu của người chơi tiếp theo.
    """
    if current_player == "X":
        return "O"
    else:
        return "X"


def get_player_input(player: str, size: int) -> Tuple[int, int]:
    """
    Nhận nước đi từ người chơi thông qua input trên console.

    Hàm sẽ:
    - Hiển thị lời nhắc cho người chơi (ví dụ: 'Lượt của X. Nhập hàng và cột:').
    - Đọc 2 số nguyên từ input (hàng, cột) theo quy ước (có thể 1-based hoặc 0-based).
    - Kiểm tra sơ bộ định dạng (phải là số, trong phạm vi bàn cờ).
      Nếu nhập sai định dạng, yêu cầu nhập lại cho đến khi hợp lệ.

    Lưu ý: Hàm này chỉ trả về tọa độ do người dùng nhập, chưa kiểm tra ô đã đánh hay chưa.

    Args:
        player: Ký hiệu người chơi hiện tại ("X" hoặc "O").
        size: Kích thước bàn cờ (ví dụ 3 cho 3x3).

    Returns:
        Một tuple (row, col) là chỉ số hàng và cột theo 0-based index.
    """
    while True: #đê hàm chạy liên tục và không dừng
        try:
            user_input = input (f"\nLượt của {player}. Nhập hàng và cột (0-{size-1}),cách nhau bởi dấu cách: ")
            row, col = map(int,user_input.split())

            #kiểm tra phạm vi nhập
            if 0 <= row <= size-1 and 0 <= col <= size-1:
                return (row, col)
            else:
                print(f"Nhập số bất kỳ từ 0 đến{size-1}")
        except ValueError:
            print ("Định dạng không hợp lệ, Vui lòng nhập lại và có dấu cách")


def play_again() -> bool:
    """
    Hỏi người chơi có muốn chơi lại ván mới hay không.

    Hàm sẽ:
    - In câu hỏi ví dụ: "Bạn có muốn chơi lại? (y/n): ".
    - Đọc input từ người dùng.
    - Chỉ chấp nhận một số ít câu trả lời (ví dụ: "y", "yes", "n", "no", không phân biệt hoa thường).
      Nếu nhập không hợp lệ, yêu cầu nhập lại.

    Returns:
        True nếu người dùng chọn chơi lại, False nếu không.
    """
    while True:
        choice = input("\nBạn có muốn chơi lại? [y/n]").strip().lower() #strip để loại bỏ khoảng trắng ng dùng nhập, lower dùng để chuyển tất cả ký tự thành thường
        if choice in ["y", "yes"]:
            return True
        elif choice in ["n", "no"]:
            return False
        else:
            print("Vui lòng nhập 'y' hoặc'n'")


def play_game(size: int = 3) -> None:
    """
    Điều khiển toàn bộ luồng chơi một ván Tic Tac Toe trên console.

    Luồng cơ bản:
        1. Tạo bàn cờ mới với kích thước `size`.
        2. Chọn người chơi bắt đầu (ví dụ "X").
        3. Lặp lại:
            - In bàn cờ.
            - Nhận tọa độ nước đi từ người chơi (get_player_input).
            - Kiểm tra hợp lệ nước đi (is_valid_move).
              Nếu không hợp lệ, thông báo lỗi và yêu cầu nhập lại.
            - Thực hiện nước đi (make_move).
            - Kiểm tra thắng (check_winner).
              Nếu thắng: in kết quả, dừng vòng lặp.
            - Kiểm tra hòa (check_draw).
              Nếu hòa: in kết quả, dừng vòng lặp.
            - Đổi lượt người chơi (switch_player).
        4. Sau khi ván đấu kết thúc, hỏi người dùng có chơi lại hay không (play_again).
           Nếu có, bắt đầu ván mới; nếu không, kết thúc chương trình.

    Args:
        size: Kích thước bàn cờ (mặc định 3 cho 3x3).

    Returns:
        None. Hàm này là hàm "main" của game, chạy vòng lặp trò chơi và in mọi thông tin ra console.
    """
    print("Chơi Tíc Tắc Toe điiiii")
    while True: 
        board = create_board(size) #in bàn cờ
        current_player = "X"
        
        

        #nhận nước đi từ người chơi
        while True:
            print_board(board)
            while True:
                row, col = get_player_input(current_player, size)

            #kiểm tra hợp lệ
                if is_valid_move(board, row, col):
                    break
                else:
                    print("Ô này đã chọn, chọn ô khác")
        
        #thực hiện nước đi 
            make_move(board, row, col, current_player)

        #kiểm tra thắng
            if check_winner(board, current_player):
                print_board(board)
                print(f"\nChúc mừng người chơi {current_player} đã chiến thắng")
                break

        #kiểm tra hòa
            if check_draw(board):
                print_board(board)
                print(f"\nVán đấu đã hòa")
                break

        #đổi lượt
            current_player = switch_player(current_player)

        #không chơi lại
        if not play_again():
            print("\nCảm ơn đã chơi")
#chạy game
if __name__ == "__main__":
    play_game()
    

