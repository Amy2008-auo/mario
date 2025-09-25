import pyautogui,time,pygame
pygame.init()
W,H=pyautogui.size()
canvas=pygame.display.set_mode((W,H))
pygame.display.set_caption("Mario vs Bowser")
bg=pygame.transform.scale(pygame.image.load("mariobg.jpg"),(W,H))
mw,mh=200,250
bw,bh=200,300
bowser=pygame.transform.scale(pygame.image.load("bowser.png"),(bw,bh))
mario=pygame.transform.scale(pygame.image.load("mario1.png"),(mw,mh))
bowser=pygame.transform.rotate(bowser,-0)
mario=pygame.transform.rotate(mario,0)
border=pygame.Rect(W/2-10,0,20,H)

def display():
    canvas.blit(bg,(0,0))
    canvas.blit(bowser,(W-200,H/2))
    canvas.blit(mario,(100,H/2))
    pygame.draw.rect(canvas,"black",border)

def main():
    while 1:
        display()
        pygame.display.update()
main()