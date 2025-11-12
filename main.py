import pygame
import sys
from utils import read_data
import pandas as pd
from class_system.product import ProductList
from class_system.customer import CustomerList
from class_system.review import ReviewList
from backend_system.recomment_system import recomment_system_for_userbase
pygame.init()
pygame.key.start_text_input()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Recommendation UI")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (50, 150, 255)
RED = (255, 50, 50)

FONT = pygame.font.Font(None, 36)

# ===============================
# HÀM VẼ ITEM
# ===============================
def draw_items(surface, items, scroll_y):
    item_width = 170
    item_height = 100
    padding = 20
    items_per_row = 4
    start_y = 0
    rects = []

    for idx, item in enumerate(items):
        row = idx // items_per_row
        col = idx % items_per_row
        x = 50 + col * (item_width + padding)
        y = start_y + row * (item_height + padding) + scroll_y

        if y + item_height < 0 or y > surface.get_height():
            continue

        rect = pygame.Rect(x, y, item_width, item_height)
        rects.append((rect, item))

        pygame.draw.rect(surface, GRAY, rect)
        name_text = FONT.render(str(item["name"]), True, BLACK)
        price_text = FONT.render(str(item["price"]), True, BLACK)
        surface.blit(name_text, (x + 10, y + 10))
        surface.blit(price_text, (x + 10, y + 50))

    return rects

# ===============================
# HÀM NHẬP TEXT
# ===============================
def get_user_input(prompt="Nhập ID của bạn:"):
    input_text = ""
    active = True

    while True:
        screen.fill(WHITE)
        title = FONT.render(prompt, True, BLACK)
        screen.blit(title, (200, 200))

        # khung nhập
        color = BLUE if active else GRAY
        pygame.draw.rect(screen, color, (200, 250, 400, 50), 2)

        # hiển thị text người dùng đang nhập
        text_surface = FONT.render(input_text, True, BLACK)
        screen.blit(text_surface, (210, 260))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # chỉ kích hoạt nếu click vào ô nhập
                active = 200 <= event.pos[0] <= 600 and 250 <= event.pos[1] <= 300

            elif event.type == pygame.KEYDOWN and active:
                if event.key == pygame.K_RETURN:
                    if input_text.strip():
                        # Trả về giá trị người dùng nhập
                        return input_text.strip()
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                elif event.unicode.isprintable():
                    input_text += event.unicode


# ===============================
# HÀM HIỂN THỊ DATAFRAME VÀ DETAIL VIEW
# ===============================
# ... (giữ nguyên các import, khởi tạo pygame, draw_items, get_user_input)

def display_dataframe(df, user_id="", default_msg="Danh sách mặc định"):
    scroll_y = 0
    items_area = pygame.Rect(0, 200, WIDTH, HEIGHT - 200)
    clicked_ids = []
    search_history = []
    search_text = ""
    active = True
    selected_item = None
    last_search = ""  # <-- lưu từ khóa cuối cùng đã search
    search_triggered = False  # <-- True nếu đã nhấn Enter

    while True:
        screen.fill(WHITE)

        # Tiêu đề
        title_text = f"Xin chào {user_id}" if user_id else default_msg
        title = FONT.render(title_text, True, BLUE)
        screen.blit(title, (50, 50))

        # Thanh tìm kiếm
        color = BLUE if active else GRAY
        search_rect = pygame.Rect(100, 120, 500, 50)
        pygame.draw.rect(screen, color, search_rect, 2)
        text_surface = FONT.render(search_text, True, BLACK)
        screen.blit(text_surface, (110, 130))

        # Nút thoát về
        exit_rect = pygame.Rect(620, 120, 150, 50)
        pygame.draw.rect(screen, RED, exit_rect)
        exit_text = FONT.render("Exit", True, WHITE)
        screen.blit(exit_text, (exit_rect.x + 20, exit_rect.y + 10))

        # Lấy danh sách items dựa trên last_search
        if last_search.strip():
            search_results = [r for r in df.to_dict("records") if last_search.lower() in r["name"].lower()]
        else:
            search_results = df.to_dict("records")

        # Hiển thị detail view nếu có item được chọn
        if selected_item:
            name_text = pygame.font.Font(None, 72).render(str(selected_item["name"]), True, BLACK)
            price_text = pygame.font.Font(None, 60).render(str(selected_item["price"]), True, RED)
            screen.blit(name_text, (WIDTH // 2 - name_text.get_width() // 2, HEIGHT // 2 - 100))
            screen.blit(price_text, (WIDTH // 2 - price_text.get_width() // 2, HEIGHT // 2))
            info_text = FONT.render("Nhấn ESC hoặc click để quay lại", True, BLUE)
            screen.blit(info_text, (WIDTH // 2 - info_text.get_width() // 2, HEIGHT - 50))
        else:
            # Vẽ items
            items_surface = pygame.Surface((items_area.width, items_area.height))
            items_surface.fill(WHITE)
            item_rects = draw_items(items_surface, search_results, scroll_y)
            screen.blit(items_surface, (items_area.x, items_area.y))

            # Nếu đã nhấn Enter mà không tìm thấy
            if search_triggered and not search_results:
                msg_text = FONT.render("Không tìm thấy sản phẩm", True, RED)
                screen.blit(msg_text, (WIDTH // 2 - msg_text.get_width() // 2, items_area.y + 20))

        pygame.display.flip()

        # EVENT
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEWHEEL and not selected_item:
                if search_results:
                    scroll_y += event.y * 20
                    scroll_y = min(scroll_y, 0)
                    scroll_y = max(scroll_y, -((len(search_results) - 1) // 4 + 1) * 120 + items_area.height)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if selected_item:
                    selected_item = None
                else:
                    if search_rect.collidepoint(event.pos):
                        active = True
                    else:
                        active = False
                    if exit_rect.collidepoint(event.pos):
                        search_text = ""
                        last_search = ""
                        search_triggered = False
                        scroll_y = 0
                        selected_item = None
                        active = True
                        yield "EXIT"  
                        continue
                    elif event.button == 1:
                        for rect, item in item_rects:
                            rect_abs = rect.move(items_area.x, items_area.y)
                            if rect_abs.collidepoint(event.pos):
                                selected_item = item
                                clicked_ids.append(item["id"])
                                break
            elif event.type == pygame.KEYDOWN:
                if selected_item and event.key == pygame.K_ESCAPE:
                    selected_item = None
                elif active and not selected_item:
                    if event.key == pygame.K_BACKSPACE:
                        search_text = search_text[:-1]
                    elif event.key == pygame.K_RETURN:
                        if search_text.strip():
                            last_search = search_text.strip()  # <-- lưu lại từ khóa
                            search_history.append(last_search)
                            search_triggered = True
                            yield last_search
                            search_text = ""  # reset ô input
                    elif event.unicode.isprintable():
                        search_text += event.unicode


# ===============================
# HÀM TẠO ITEMS MẶC ĐỊNH
# ===============================
def default_items(id, product,customer,review, df = '', recomment = False):
    df_re = pd.DataFrame(columns = ['id', 'name', 'price'])
    if (recomment == False):
        for i in range(len(df)):
            prod = product.search_product_with_ID(df[i]['id'])
            df_re.loc[len(df_re)] = {'id': prod.productID, 'name': prod.productName, 'price' : f'{prod.price}$'}
    else:
        recomment_type = recomment_system_for_userbase(customer.search_customer_with_ID(id),customer.customerlist, review, product )
        for prod in product.productlist:
            if (prod.productType in recomment_type):
                df_re.loc[len(df_re)] = {'id': prod.productID, 'name': prod.productName, 'price' : f'{prod.price}$'}
    return df_re if len(df_re) != 0 else pd.DataFrame(columns=['id', 'name', 'price'])

# ===============================
# MAIN
# ===============================

def check_id_cus(self, input_id):
    return True if self.search_customer_with_ID(input_id) else False 

if __name__ == "__main__":
    
    customer_dataframe = read_data.read_customer_data()
    product_dataframe = read_data.read_product_data()
    review_dataframe = read_data.read_review_data()
    product = ProductList()
    customer = CustomerList()
    review = ReviewList(customer, product)
    product.add_product_from_dataframe(product_dataframe)
    customer.add_customer_from_dataframe(customer_dataframe)
    review.add_review_from_dataframe(review_dataframe)

    user_id = get_user_input("Enter your ID:")
    

    while(check_id_cus(customer, user_id) != True):
        user_id = get_user_input("Enter your ID:")
    df = default_items(id = user_id, product=product, customer=customer,review=review, df=product.search('caffe'), recomment = True)
    name = customer.search_customer_with_ID(user_id).customerName
    print(user_id)

    while True:
        # mở giao diện hiển thị df hiện tại
        for keyword in display_dataframe(df, name):
            if keyword == 'EXIT':
                df = default_items(id = user_id, product=product,customer=customer,review= review, df=product.search('caffe'), recomment = True)
            else:
                df = default_items(id = user_id, product=product,customer=customer,review= review, df=product.search(keyword.lower()), recomment = False)
            print("Người dùng vừa tìm kiếm:", keyword)
            print(df)
            break  # quay lại while để vẽ lại màn hình với df mới