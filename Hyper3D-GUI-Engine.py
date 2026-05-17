import pygame
import math
import random
import sys

# --- User Interaction (Terminal Input) ---
print("="*50)
print("       PYTHON ULTRA-ADVANCED CORE SYSTEM v2.0")
print("="*50)
user_input = input("Enter Operator Name to Initialize: ").upper()
if not user_input: user_input = "GUEST_USER"
print(f"\n[SYSTEM]: Access Granted for {user_input}...")
print("[SYSTEM]: Launching Hyper-3D GUI Engine...")

class Config:
    RES = WIDTH, HEIGHT = 1100, 800  # थोड़ा बड़ा और बेहतर व्यू
    FPS = 60
    NAME = user_input
    
    # Premium Cyberpunk Matrix Color Palette
    COLOR_CORE = (255, 215, 0)       # Cyber Gold
    COLOR_GLOW = (138, 43, 226)      # Neon Violet
    COLOR_CUI = (0, 255, 150)        # Matrix Green
    COLOR_ALERT = (255, 50, 50)      # Neon Red (Alerts)
    COLOR_BG = (3, 1, 10)            # Deep Space Black-Purple

class Particle:
    def __init__(self):
        self.reset()
        # रैंडम डेप्थ देने के लिए शुरुआती Z वैल्यू
        self.z = random.randrange(1, 600)

    def reset(self):
        self.x = random.randrange(-300, 300)
        self.y = random.randrange(-300, 300)
        self.z = 600
        self.color = random.choice([
            (random.randint(150, 255), 0, random.randint(200, 255)), # Bright Violet
            (0, random.randint(200, 255), random.randint(150, 255)), # Cyan/Green
            (255, 215, 0) # Gold stars
        ])

    def project_and_draw(self, surf, ax, ay, speed_z):
        # तारों को अपनी तरफ आते हुए (Warp Drive Effect) दिखाने के लिए Z कम करना
        self.z -= speed_z
        if self.z <= 0:
            self.reset()

        # 3D Rotation Math around X and Y axis
        ry = self.y * math.cos(ax) - self.z * math.sin(ax)
        rz = self.y * math.sin(ax) + self.z * math.cos(ax)
        rx = self.x * math.cos(ay) + rz * math.sin(ay)
        rz = -self.x * math.sin(ay) + rz * math.cos(ay)

        # 3D perspective projection
        depth = 600 / (rz + 600)
        px = rx * depth + Config.WIDTH // 2
        py = ry * depth + Config.HEIGHT // 2

        size = max(1, int(5 * depth))
        alpha = max(0, min(255, int(255 * (1 - self.z / 600))))
        
        if 0 < px < Config.WIDTH and 0 < py < Config.HEIGHT:
            pt_surf = pygame.Surface((size*2, size*2), pygame.SRCALPHA)
            pygame.draw.circle(pt_surf, (*self.color, alpha), (size, size), size)
            surf.blit(pt_surf, (px-size, py-size))
            return (px, py, depth) # लाइन्स जोड़ने के लिए कोआर्डिनेट्स रिटर्न करना
        return None

class Engine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(Config.RES)
        pygame.display.set_caption(f"⚡ CORE_OPERATOR_INTERFACE // {Config.NAME} ⚡")
        self.clock = pygame.time.Clock()
        
        # Advanced Fonts Loading
        self.font_main = pygame.font.SysFont("monospace", 90, bold=True)
        self.font_cui = pygame.font.SysFont("monospace", 14)
        
        self.particles = [Particle() for _ in range(350)] # बैलेंस काउंट फॉर नो-लैग
        self.angle_x = self.angle_y = 0
        self.time = 0
        
        # फेक लाइव हैकर लॉग्स का सिस्टम
        self.log_pool = [
            "INJECTING MULTI-THREADED PAYLOAD...",
            "SHANNON ENTROPY MODULE: LOADED",
            "SCANNING FOR PLAIN TEXT REPOS...",
            "CRITICAL VULNERABILITY DETECTED AT PORT 8080",
            "TANTRA ENGINE: ONLINE",
            "BYPASSING SECURITY FIREWALL...",
            "EXTRACTING CRYPTO VAULT...",
            "COMPILING GRAPHICS SHADERS...",
            "CLEANING LOG FILES FROM SYSTEM..."
        ]
        self.live_logs = ["[SYSTEM]: Initializing GUI Interface..."]

    def draw_3d_text(self, text, ay):
        scale_x = math.cos(ay)
        txt_surf = self.font_main.render(text, True, Config.COLOR_CORE)
        w, h = txt_surf.get_size()
        
        new_w = max(1, int(w * abs(scale_x)))
        scaled_txt = pygame.transform.scale(txt_surf, (new_w, h))
        rect = scaled_txt.get_rect(center=(Config.WIDTH//2, Config.HEIGHT//2))
        
        # --- साइबर गिल्च/नियॉन शैडो इफ़ेक्ट ---
        # 1. पर्पल बैक-ग्लो
        glow_surf = self.font_main.render(text, True, (100, 0, 150))
        scaled_glow = pygame.transform.scale(glow_surf, (max(1, int(w * abs(scale_x * 1.05))), h))
        self.screen.blit(scaled_glow, scaled_glow.get_rect(center=(Config.WIDTH//2 + 4, Config.HEIGHT//2 + 4)))
        
        # 2. रैंडम होरिजेंटल ग्लिच लाइन (हैकर्स वाइब)
        if random.random() < 0.15:
            glitch_w = max(1, int(w * abs(scale_x * random.uniform(0.8, 1.2))))
            glitch_surf = pygame.transform.scale(txt_surf, (glitch_w, int(h * random.uniform(0.1, 0.3))))
            self.screen.blit(glitch_surf, (rect.x + random.randint(-15, 15), rect.y + random.randint(0, h)))
            
        self.screen.blit(scaled_txt, rect)

    def run(self):
        while True:
            self.screen.fill(Config.COLOR_BG)
            mx, my = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # माउस की पोजीशन के हिसाब से रोटेशन स्पीड को इंटरएक्टिव बनाना
            dx = (mx - Config.WIDTH // 2) * 0.00005
            dy = (my - Config.HEIGHT // 2) * 0.00005
            
            self.angle_x += 0.01 + dy
            self.angle_y += 0.015 + dx
            self.time += 0.05

            # 1. 3D स्टारफील्ड/पार्टिकल्स + कनेक्टिंग नोड नेटवर्क
            coords = []
            for p in self.particles:
                res = p.project_and_draw(self.screen, self.angle_x, self.angle_y, speed_z=3)
                if res and len(coords) < 40: # परफॉरमेंस सही रखने के लिए केवल पास वाले नोड्स जोड़ना
                    coords.append(res)
                    
            # पास-पास वाले तारों के बीच साइबर नेटवर्क लाइन्स खींचना
            for i in range(len(coords)):
                for j in range(i+1, len(coords)):
                    dist = math.hypot(coords[i][0]-coords[j][0], coords[i][1]-coords[j][1])
                    if dist < 80:
                        alpha = int(50 * (1 - dist/80))
                        line_surf = pygame.Surface(Config.RES, pygame.SRCALPHA)
                        pygame.draw.line(line_surf, (*Config.COLOR_GLOW, alpha), (coords[i][0], coords[i][1]), (coords[j][0], coords[j][1]), 1)
                        self.screen.blit(line_surf, (0,0))

            # 2. 3D टेक्स्ट विद रोटेशन एंड ग्लिच
            self.draw_3d_text(Config.NAME, self.angle_y)

            # 3. लाइव टर्मिनल हैकर लॉग्स (बॉटम लेफ्ट में रोल होंगे)
            if random.random() < 0.03:  # समय-समय पर नया लॉग जोड़ना
                self.live_logs.append(f"[{pygame.time.get_ticks()}] {random.choice(self.log_pool)}")
                if len(self.live_logs) > 6:
                    self.live_logs.pop(0)

            # 4. कस्टमाइज्ड CUI ओवरले (HUD Display)
            stats = [
                f"► SYS_INTERFACE : INTERACTIVE_3D_MATRIX_v2.0",
                f"► CORE_OPERATOR : {Config.NAME}",
                f"► CAM_ROT_VECTOR: [{self.angle_x:.3f}, {self.angle_y:.3f}]",
                f"► NODE_COUNT     : {len(self.particles)} UNITS",
                f"► ENGINE_STATUS : RUNNING // EXCELLENT"
            ]
            for i, s in enumerate(stats):
                txt = self.font_cui.render(s, True, Config.COLOR_CUI)
                self.screen.blit(txt, (20, 25 + i*22))

            # राइट साइड में लाइव कंसोल लॉग्स प्रिंट करना
            for i, log in enumerate(self.live_logs):
                log_txt = self.font_cui.render(log, True, (0, 200, 255) if "SYSTEM" in log else Config.COLOR_CUI)
                self.screen.blit(log_txt, (Config.WIDTH - 450, 25 + i*22))

            # बॉटम स्टेटस प्रोग्रेस बार
            pygame.draw.rect(self.screen, (15, 10, 35), (0, Config.HEIGHT-35, Config.WIDTH, 35))
            pygame.draw.line(self.screen, Config.COLOR_CORE, (0, Config.HEIGHT-35), (Config.WIDTH, Config.HEIGHT-35), 2)
            
            load_bar = int((math.sin(self.time * 0.4) + 1) * 50)
            status_str = f"⚡ SECURITY SCAN: [{'#' * (load_bar // 4)}{'-' * (25 - (load_bar // 4))}] {load_bar * 2}% ENCRYPTED"
            status_txt = self.font_cui.render(status_str, True, Config.COLOR_CUI if load_bar > 15 else Config.COLOR_ALERT)
            self.screen.blit(status_txt, (20, Config.HEIGHT-26))

            pygame.display.flip()
            self.clock.tick(Config.FPS)

if __name__ == "__main__":
    Engine().run()
