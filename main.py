import pygame
pygame.init()
from Engine.StateManager import StateManager
from Engine.ResourceManager import ResourceManager
from Engine.Resources import Texture2D, Audio
from State_Level import State_Level
from State_MainMenu import State_MainMenu
from State_GameOver import State_GameOver
from Engine.Vector2 import Vector2
from Engine.Utilities import MYCOLOR

FPS = 60
WIN_DIMENSION = (960, 640)

# Game Global
WIN = pygame.display.set_mode(WIN_DIMENSION)

# Setup window
pygame.display.set_caption("Lukso BIBI!")

# Global Var
rm = ResourceManager()
sm = StateManager(rm, WIN)


def InitializeResources():
    rm.AddTexture(Texture2D("duck", "Assets\\duck.png"))
    duck_texture = rm.GetTexture("duck")
    duck_texture.tex = pygame.transform.scale(duck_texture.tex, (70, 70))  
    duck_texture.rect = Vector2(70, 70) 
    
    # Front: Main Menu
    rm.AddTexture(Texture2D("BackgroundMain", "Assets\\front.png"))
    backgroundmain_texture =rm.GetTexture("BackgroundMain")
    backgroundmain_texture.tex = pygame.transform.scale(backgroundmain_texture.tex, (960, 640)) 
    backgroundmain_texture.rect = Vector2(960, 640) 
    
    # Instructions
    rm.AddTexture(Texture2D("BackgroundLevel", "Assets\\instructions.png"))
    backgroundlevel_texture =rm.GetTexture("BackgroundLevel")
    backgroundlevel_texture.tex = pygame.transform.scale(backgroundlevel_texture.tex, (960, 640)) 
    backgroundlevel_texture.rect = Vector2(960, 640)  

    # Credits
    rm.AddTexture(Texture2D("BackgroundCredits", "Assets\\creditsfinal.png"))
    backgroundcredits_texture =rm.GetTexture("BackgroundCredits")
    backgroundcredits_texture.tex = pygame.transform.scale(backgroundcredits_texture.tex, (960, 640))  
    backgroundcredits_texture.rect = Vector2(960, 640)
    
    # All levels cleared
    rm.AddTexture(Texture2D("BackgroundCleared", "Assets\\completed.png"))
    backgroundcleared_texture =rm.GetTexture("BackgroundCleared")
    backgroundcleared_texture.tex = pygame.transform.scale(backgroundcleared_texture.tex, (960, 640))  
    backgroundcleared_texture.rect = Vector2(960, 640)  
    
    # Game Over
    rm.AddTexture(Texture2D("BackgroundDied", "Assets\\died.png"))
    backgrounddied_texture =rm.GetTexture("BackgroundDied")
    backgrounddied_texture.tex = pygame.transform.scale(backgrounddied_texture.tex, (960, 640))  
    backgrounddied_texture.rect = Vector2(960, 640)  
    
    rm.AddTexture(Texture2D("Brick", "Assets\\Brick.png"))
    rm.AddTexture(Texture2D("Black", "Assets\\Black.png"))
    rm.GetTexture("Black").tex.set_alpha(128)
    rm.AddTexture(Texture2D("Checkpoint_Active", "Assets\\Checkpoint_Active.png"))
    rm.AddTexture(Texture2D("Checkpoint_NotActive", "Assets\\Checkpoint_NotActive.png"))
    rm.AddTexture(Texture2D("Startpoint", "Assets\\Startpoint.png"))
    rm.AddTexture(Texture2D("Endpoint", "Assets\\Endpoint.png"))
    
    # bread
    rm.AddTexture(Texture2D("bread", "Assets\\bread.png"))
    bread_texture = rm.GetTexture("bread")    
    bread_texture.tex = pygame.transform.scale(bread_texture.tex, (40, 40))  
    bread_texture.rect = Vector2(40, 40)  
    
    rm.AddTexture(Texture2D("Slope", "Assets\\Slope.png"))
    rm.AddTexture(Texture2D("Spike", "Assets\\Spike.png"))
    rm.AddTexture(Texture2D("JumpPad", "Assets\\JumpPad.png"))
    

# sfx
    rm.AddAudioClip(Audio("Selecting", "Assets\\SFX\\blipSelect.wav"))
    rm.GetAudioClip("Selecting").source.set_volume(0.4)
    rm.AddAudioClip(Audio("Checkpoint", "Assets\\SFX\\checkpoint.wav"))
    rm.GetAudioClip("Checkpoint").source.set_volume(0.4)
    rm.AddAudioClip(Audio("Hit", "Assets\\SFX\\hitHurt.wav"))
    rm.GetAudioClip("Hit").source.set_volume(0.4)
    rm.AddAudioClip(Audio("Jump", "Assets\\SFX\\jump.wav"))
    rm.GetAudioClip("Jump").source.set_volume(0.15)
    rm.AddAudioClip(Audio("PickupCoin", "Assets\\SFX\\pickupCoin.wav"))
    rm.GetAudioClip("PickupCoin").source.set_volume(0.2)
    rm.AddAudioClip(Audio("JumpPad", "Assets\\SFX\\jumpPad.wav"))
    rm.GetAudioClip("JumpPad").source.set_volume(0.3)
    rm.AddAudioClip(Audio("MainMenuBGM", "Assets\\SFX\\mainMenuBGM.wav"))
    rm.GetAudioClip("MainMenuBGM").source.set_volume(0.3)
    rm.AddAudioClip(Audio("inGameBGM", "Assets\\SFX\\duck.mp3"))
    rm.GetAudioClip("inGameBGM").source.set_volume(1.0)
    
    #rm.AddAudioClip(Audio("PickupCoin", "Assets\\SFX\\pickupCoin.wav"))
    #rm.GetAudioClip("PickupCoin").source.set_volume(0.2)

    rm.InitFont()

def InitializeStates():
    sm.AddState(State_Level)
    sm.AddState(State_MainMenu)
    sm.AddState(State_GameOver)
    sm.ChangeState(State_MainMenu.statename)

def GetDeltaTime(getTicksLastFrame = [0]):
    t = pygame.time.get_ticks()
    # deltaTime in seconds.
    deltaTime = (t - getTicksLastFrame[0]) / 1000.0
    getTicksLastFrame[0] = t
    return deltaTime

# Game Loop
def main():
    InitializeResources()
    InitializeStates()
    clock = pygame.time.Clock()
    run = True
    while run:
        if sm.IsStateChanged():
            sm.LoadNewState()

        clock.tick(FPS)

        # Events
        eventList = pygame.event.get()
        for event in eventList:
            if event.type == pygame.QUIT:
                run = False

        # State Update
        sm.UpdateState(eventList, GetDeltaTime())

        if sm.IsStateChanged():
            if sm.isQuit():
                run = False
            else:
                sm.UnloadCurrentState()

        pygame.display.flip()

    sm.CleanUp()
    pygame.quit()

if __name__ == "__main__":
    main()