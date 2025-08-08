import pygame

# 게임 윈도우 크기
WINDOW_WIDTH, WINDOW_HEIGHT = 1000, 800

# 색 정의
BLACK, WHITE, RED, GREEN, BLUE = (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 255, 0), (0, 0, 255)

# Pygame 초기화
pygame.init()

# 윈도우 제목
pygame.display.set_caption("Ball")

# 윈도우 생성
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# 게임 화면 업데이트 속도
clock = pygame.time.Clock()

#공 초기위치, 크기, 속도
ball_x1, ball_y1 = int(WINDOW_WIDTH / 2), int(WINDOW_HEIGHT / 2)
ball_x2, ball_y2 = 100, 300
ball_x3, ball_y3 = 400, 100
ball_x4, ball_y4 = 500, 200
ball_x5, ball_y5 = 600, 100
ball_dx1, ball_dy1 = 12, 12
ball_dx2, ball_dy2 = 8, 8
ball_dx3, ball_dy3 = 6, 6
ball_dx4, ball_dy4 = 4, 4
ball_dx5, ball_dy5 = 2, 2
ball_size1 = 20
ball_size2 = 20
ball_size3 = 20
ball_size4 = 20
ball_size5 = 20

# 게임 종료 전까지 반복
done = False    # 게임이 진행중인지 확인하는 변수
# done이 True라면 게임이 계속 진행중이라는 의미

# 게임 반복 구간
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

        # 게임 로직 구간
        # 속도에 따라 위치 변경
        ball_x1 += ball_dx1
        ball_y1 += ball_dy1

        ball_x2 += ball_dx2
        ball_y2 += ball_dy2

        ball_x3 += ball_dx3
        ball_y3 += ball_dy3

        ball_x4 += ball_dx4
        ball_y4 += ball_dy4

        ball_x5 += ball_dx5
        ball_y5 += ball_dy5

        #공이 윈도우 경계에서
        if (ball_x1 + ball_size1) > WINDOW_WIDTH or (ball_x1 - ball_size1) < 0:
            ball_dx1 *= -1 # ball_dx = ball_dx * -1
        if (ball_y1 + ball_size1) > WINDOW_HEIGHT or (ball_y1 - ball_size1) < 0:
            ball_dy1 *= -1 # ball_dx = ball_dy * -1

        if (ball_x2 + ball_size2) > WINDOW_WIDTH or (ball_x2 - ball_size2) < 0:
            ball_dx2 *= -1 # ball_dx = ball_dx * -1
        if (ball_y2 + ball_size2) > WINDOW_HEIGHT or (ball_y2 - ball_size2) < 0:
            ball_dy2 *= -1 # ball_dx = ball_dy * -1

        if (ball_x3 + ball_size3) > WINDOW_WIDTH or (ball_x3 - ball_size3) < 0:
            ball_dx3 *= -1 # ball_dx = ball_dx * -1
        if (ball_y3 + ball_size3) > WINDOW_HEIGHT or (ball_y3 - ball_size3) < 0:
            ball_dy3 *= -1 # ball_dx = ball_dy * -1

        if (ball_x4 + ball_size4) > WINDOW_WIDTH or (ball_x4 - ball_size4) < 0:
            ball_dx4 *= -1 # ball_dx = ball_dx * -1
        if (ball_y4 + ball_size4) > WINDOW_HEIGHT or (ball_y4 - ball_size4) < 0:
            ball_dy4 *= -1 # ball_dx = ball_dy * -1

        if (ball_x5 + ball_size5) > WINDOW_WIDTH or (ball_x5 - ball_size5) < 0:
            ball_dx4 *= -1 # ball_dx = ball_dx * -1
        if (ball_y5 + ball_size5) > WINDOW_HEIGHT or (ball_y5 - ball_size5) < 0:
            ball_dy5 *= -1 # ball_dx = ball_dy * -1

    # 윈도우 화면 채우기
    screen.fill(WHITE)
    # 화면 그리기 구간
    # ball 그리기
    pygame.draw.circle(screen, RED, [ball_x1, ball_y1], ball_size1, 0)
    pygame.draw.circle(screen, BLUE, [ball_x2, ball_y2], ball_size2, 0)
    pygame.draw.circle(screen, GREEN, [ball_x3, ball_y3], ball_size3, 0)
    pygame.draw.circle(screen, BLACK, [ball_x4, ball_y4], ball_size4, 0)
    pygame.draw.circle(screen, GREEN, [ball_x5, ball_y5], ball_size5, 0)

    # 화면 업데이트
    pygame.display.flip()

    # 초당 60 프레임으로 업데이트
    clock.tick(60)

# 게임 종료
pygame.quit()