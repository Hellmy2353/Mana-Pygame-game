import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI (1. uzlabojums: Tēma "Picas vācējs", krāsas, izmēri) ---
PLATUMS = 700
AUGSTUMS = 500
FONA_KRASA = (35, 25, 20)         # Tumši brūns fons (kā cepeškrāsns / galds)
SPELETAJA_KRASA = (70, 180, 255)  # Gaiši zils pavārs / spēlētājs
MONETAS_KRASA = (255, 190, 30)    # Zeltaina pica
SKERSLA_KRASA = (220, 50, 50)     # Sarkans bīstamais šķērslis (piedegusi panna)
TEKSTA_KRASA = (255, 255, 255)    # Balts teksts
ATRUMS = 6                        # 2. uzlabojums: Pielāgots ātrums

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Picas vācējs")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
mazais_fonts = pygame.font.SysFont("Arial", 16) # 4. uzlabojums: Fonts norādei

# 3. uzlabojums: Skaņas ielāde (failam moneta.wav jābūt tajā pašā mapē)
try:
    skana = pygame.mixer.Sound("moneta.wav")
    ir_skana = True
except FileNotFoundError:
    ir_skana = False

# Spēlētājs, pica (monēta) un bīstamais šķērslis
speletajs = pygame.Rect(330, 230, 42, 42)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 28, 28)
skerslis = pygame.Rect(250, 120, 45, 45) # 2. uzlabojums (Bonuss): Bīstamais šķērslis
punkti = 0

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # B) Spēlētāja kustība ar bultiņām (un loga robežu pārbaude)
    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_LEFT] and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if taustini[pygame.K_UP] and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # C) Sadursmes pārbaude: vai spēlētājs savāca picu?
    if speletajs.colliderect(moneta):
        punkti += 1
        if ir_skana:
            skana.play() # 3. uzlabojums: Atskaņo skaņu
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)

    # 2. uzlabojums (Bonuss): Sadursme ar bīstamo šķērsli
    if speletajs.colliderect(skerslis) and punkti > 0:
        punkti -= 1
        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)

    # D) Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)
    pygame.draw.rect(ekrans, SPELETAJA_KRASA, speletajs)
    pygame.draw.ellipse(ekrans, MONETAS_KRASA, moneta)
    pygame.draw.rect(ekrans, SKERSLA_KRASA, skerslis) # Uzzīmē bīstamo šķērsli

    # Punktu attēlošana
    teksts = fonts.render(f"Punkti: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))

    # 4. uzlabojums: Lietotāja norāde augšējā labajā stūrī (UX)
    norade = mazais_fonts.render("Vadība: bultiņas | Mērķis: 10 p.", True, (200, 200, 200))
    ekrans.blit(norade, (PLATUMS - 245, 14))

    # 2. uzlabojums: Uzvaras paziņojums pie 10 punktiem
    if punkti >= 10:
        uzvara = fonts.render("TU UZVARĒJI!", True, (255, 215, 0))
        ekrans.blit(uzvara, (PLATUMS // 2 - 90, AUGSTUMS // 2 - 20))

    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)

pygame.quit()
