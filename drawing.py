import pygame

# 게임 윈도우 크기
WINDOW_WIDTH, WINDOW_HEIGHT = 600, 700

# 색 정의
BLACK, WHITE, RED, GREEN, BLUE = (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 255, 0), (0, 0, 255)

# Pygame 초기화
pygame.init()

# 윈도우 제목
pygame.display.set_caption("Pygame")

# 윈도우 생성
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# 게임 화면 업데이트 속도
clock = pygame.time.Clock()

# 게임 종료 전까지 반복
done = False    # 게임이 진행중인지 확인하는 변수
# done이 True라면 게임이 계속 진행중이라는 의미

# 게임 반복 구간
while not done: # 게임이 진행되는 동안 계속 반복 작업을 하는 while 루프
    # 이벤트 반복 구간
    for event in pygame.event.get():
        # 어떤 이벤트가 발생했는지 확인
        if event.type == pygame.QUIT:
            # QUIT는 윈도우 창을 닫을 때 발생하는 이벤트
            # 창이 닫히는 이벤트가 발생했다면
            done = True # 반복을 중단시켜 게임 종료
        # 게임 로직 구간

    # 화면 삭제 구간

    # 윈도우 화면 채우기
    screen.fill(WHITE)

    # 화면 그리기 구간
    # 선 그리기
    pygame.draw.line(screen, RED, [50,50], [500,50], 4)
    pygame.draw.line(screen, GREEN, [50,100], [500,100], 4)
    pygame.draw.line(screen, BLUE, [50,150], [500,150], 4)
    # 사각형 그리기
    pygame.draw.rect(screen, RED, [50,200, 150, 150], 4)
    # 다각형 그리기
    pygame.draw.polygon(screen, GREEN, [[350,200], [250,350], [450,350]], 4)
    # 원형 그리기
    pygame.draw.circle(screen, BLUE, [150, 450], 60, 4)
    # 타원 그리기
    pygame.draw.ellipse(screen, BLACK, [250,400,200,100], 0)
    # 폰트 선택
    font = pygame.font.SysFont('FixedSys', 40, True, False)
    # 텍스트
    text = font.render("Hello, pyGame!", True, BLACK)
    # 화면에 텍스트 표시
    screen.blit(text, [200,600])
    
    # 화면 업데이트
    pygame.display.flip()

    # 초당 60 프레임으로 업데이트
    clock.tick(60)

# 게임 종료
pygame.quit()