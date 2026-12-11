import re, sys

P = "esp32_marauder/configs.h"
s = open(P, encoding="utf-8", errors="ignore").read()

if "MARAUDER_TDISPLAY" in s:
    print("Already patched, nothing to do.")
    sys.exit(0)

FEATURES = """  //// TTGO T-Display (added by patch)
  #ifdef MARAUDER_TDISPLAY
    #define HAS_BT
    #define HAS_BUTTONS
    #define HAS_SCREEN
    #define HAS_MINI_SCREEN
  #endif

"""

BUTTONS = """    #ifdef MARAUDER_TDISPLAY
      // T-Display has two buttons: GPIO0 (top) and GPIO35 (bottom)
      #define L_BTN -1
      #define C_BTN 0
      #define U_BTN -1
      #define R_BTN -1
      #define D_BTN 35

      #define HAS_D
      #define HAS_C

      #define L_PULL true
      #define C_PULL true
      #define U_PULL true
      #define R_PULL true
      #define D_PULL true
    #endif

"""

DISPLAY = """    #if defined(MARAUDER_TDISPLAY)
      #define CHAN_PER_PAGE 7

      #define MARAUDER_M5STICKC // reuse the 135x240 mini-screen layout

      #define SCREEN_CHAR_WIDTH 40
      #define TFT_MOSI 19
      #define TFT_SCLK 18
      #define TFT_CS 5
      #define TFT_DC 16
      #define TFT_RST 23
      #define TFT_BL 4
      #define TOUCH_CS -1

      #define SCREEN_BUFFER
      #define MAX_SCREEN_BUFFER 9
      #define BANNER_TEXT_SIZE 1

      #ifndef TFT_WIDTH
        #define TFT_WIDTH 135
      #endif

      #ifndef TFT_HEIGHT
        #define TFT_HEIGHT 240
      #endif

      #define GRAPH_VERT_LIM TFT_HEIGHT/2 - 1
      #define EXT_BUTTON_WIDTH 0
      #define SCREEN_ORIENTATION 1

      #define CHAR_WIDTH 6
      #define SCREEN_WIDTH TFT_HEIGHT
      #define SCREEN_HEIGHT TFT_WIDTH
      #define HEIGHT_1 TFT_WIDTH
      #define WIDTH_1 TFT_WIDTH
      #define STANDARD_FONT_CHAR_LIMIT (TFT_WIDTH/6)
      #define TEXT_HEIGHT (TFT_HEIGHT/10)
      #define BOT_FIXED_AREA 0
      #define TOP_FIXED_AREA 48
      #define YMAX TFT_HEIGHT
      #define minimum(a,b)     (((a) < (b)) ? (a) : (b))
      #define MENU_FONT &FreeMono9pt7b
      #define BUTTON_SCREEN_LIMIT 6
      #define BUTTON_ARRAY_LEN BUTTON_SCREEN_LIMIT
      #define STATUS_BAR_WIDTH (TFT_HEIGHT/16)
      #define LVGL_TICK_PERIOD 6

      #define FRAME_X 100
      #define FRAME_Y 64
      #define FRAME_W 120
      #define FRAME_H 50

      #define REDBUTTON_X FRAME_X
      #define REDBUTTON_Y FRAME_Y
      #define REDBUTTON_W (FRAME_W/2)
      #define REDBUTTON_H FRAME_H

      #define GREENBUTTON_X (REDBUTTON_X + REDBUTTON_W)
      #define GREENBUTTON_Y FRAME_Y
      #define GREENBUTTON_W (FRAME_W/2)
      #define GREENBUTTON_H FRAME_H

      #define STATUSBAR_COLOR 0x4A49
    #endif

"""

def patch(pattern, fn, text, label):
    new, n = re.subn(pattern, fn, text, count=1)
    if n != 1:
        sys.exit("PATCH FAILED at: " + label + " (configs.h layout changed?)")
    return new

s = patch(r'[ \t]*//#define MARAUDER_POOM[^\n]*\n',
          lambda m: m.group(0) + "  #define MARAUDER_TDISPLAY\n", s, "board target")
s = patch(r'#define HARDWARE_NAME "POOM"[^\n]*\n',
          lambda m: m.group(0) + '  #elif defined(MARAUDER_TDISPLAY)\n    #define HARDWARE_NAME "TTGO T-Display"\n', s, "hardware name")
s = patch(r'[ \t]*// The bare XIAO carrier has no SD hardware',
          lambda m: FEATURES + m.group(0), s, "board features")
s = patch(r'[ \t]*#endif\s*\n[ \t]*//// END BUTTON DEFINITIONS',
          lambda m: BUTTONS + m.group(0), s, "buttons")
s = patch(r'[ \t]*#endif\s*\n[ \t]*//// END DISPLAY DEFINITIONS',
          lambda m: DISPLAY + m.group(0), s, "display")

open(P, "w", encoding="utf-8").write(s)
print("configs.h patched for TTGO T-Display.")
