import pygame
import os

# 게임 윈도우 크기
WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600

# 색 정의
BLACK, WHITE, RED, GREEN, BLUE = (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 255, 0), (0, 0, 255)

# Pygame 초기화
pygame.init()

# 윈도우 제목
pygame.display.set_caption("Sound")

# 윈도우 생성
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# 게임 화면 업데이트 속도
clock = pygame.time.Clock()

# create a keyboard image...
# set asset path
current_path = os.path.dirname(__file__)
assets_path = os.path.join(current_path, 'assets')
# load background image
background_image = pygame.image.load(os.path.join(assets_path, 'equalizer.png'))
# load bgm
pygame.mixer.music.load(os.path.join(assets_path, 'bgm.mp3'))
pygame.mixer.music.play(-1)
# load effect music
sound = pygame.mixer.Sound(os.path.join(assets_path, 'sound.mp3'))

# 게임 종료 전까지 반복
done = False    # 게임이 진행중인지 확인하는 변수
# done이 True라면 게임이 계속 진행중이라는 의미

# 게임 반복 구간
while not done: # 게임이 진행되는 동안 계속 반복 작업을 하는 while 루프
    # 이벤트 반복 구간
    for event in pygame.event.get():
        # 어떤 이벤트가 발생했는지 확인
        if event.type == pygame.QUIT:
            done = True # 반복을 중단시켜 게임 종료
        if event.type == pygame.MOUSEBUTTONDOWN:
            sound.play()
        # 게임 로직 구간

    # 화면 삭제 구간

    # 윈도우 화면 채우기
    screen.fill(BLACK)

    # 화면 그리기 구간
    # draw background image
    screen.blit(background_image, background_image.get_rect())

    # 화면 업데이트
    pygame.display.flip()

    # 초당 60 프레임으로 업데이트
    clock.tick(60)

# 게임 종료
pygame.quit()