// The T-Display has no status LED. These empty functions satisfy the
// M5Stick-C LED calls that Marauder expects, so the linker is happy.
#include "configs.h"

#ifdef MARAUDER_TDISPLAY
#include "stickc_led.h"

void stickcLED::RunSetup() {}
void stickcLED::main() {}
void stickcLED::offLED() {}
void stickcLED::sniffLED() {}
void stickcLED::attackLED() {}
#endif
