# PR Annotation: 3245442075

## 📊 PR Metadata

- **PR ID:** 3245442075
- **PR Number:** #2227
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/commaai/panda/pull/2227

## 📈 Code Change Statistics

- **Files Changed:** 10
  - Source files: 7
  - Test files: 3
  - Doc files: 0
  - Config files: 0
- **Lines:** +12 / -781 (total churn: 793)
- **File types:** .h:6|.py:4

---

## 📝 PR Title

```
Deprecate white and black pandas
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

board/boards/black.h|board/boards/board_declarations.h|board/boards/dos.h|board/boards/white.h|board/stm32f4/board.h|scripts/black_white_loopback_test.py|scripts/black_white_relay_endurance.py|scripts/black_white_relay_test.py|tests/hitl/conftest.py|board/stm32f4/lladc.h

---

## 🔧 Code Patches (Full Diffs)

@@ -1,130 +0,0 @@
-#pragma once
-
-#include "board_declarations.h"
-
-// /////////////////////////////// //
-// Black Panda (STM32F4) + Harness //
-// /////////////////////////////// //
-
-static void black_enable_can_transceiver(uint8_t transceiver, bool enabled) {
-  switch (transceiver){
-    case 1U:
-      set_gpio_output(GPIOC, 1, !enabled);
-      break;
-    case 2U:
-      set_gpio_output(GPIOC, 13, !enabled);
-      break;
-    case 3U:
-      set_gpio_output(GPIOA, 0, !enabled);
-      break;
-    case 4U:
-      set_gpio_output(GPIOB, 10, !enabled);
-      break;
-    default:
-      print("Invalid CAN transceiver ("); puth(transceiver); print("): enabling failed\n");
-      break;
-  }
-}
-
-static void black_set_usb_load_switch(bool enabled) {
-  set_gpio_output(GPIOB, 1, !enabled);
-}
-
-static void black_set_can_mode(uint8_t mode) {
-  black_enable_can_transceiver(2U, false);
-  black_enable_can_transceiver(4U, false);
-  switch (mode) {
-    case CAN_MODE_NORMAL:
-    case CAN_MODE_OBD_CAN2:
-      if ((bool)(mode == CAN_MODE_NORMAL) != (bool)(harness.status == HARNESS_STATUS_FLIPPED)) {
-        // B12,B13: disable OBD mode
-        set_gpio_mode(GPIOB, 12, MODE_INPUT);
-        set_gpio_mode(GPIOB, 13, MODE_INPUT);
-
-        // B5,B6: normal CAN2 mode
-        set_gpio_alternate(GPIOB, 5, GPIO_AF9_CAN2);
-        set_gpio_alternate(GPIOB, 6, GPIO_AF9_CAN2);
-        black_enable_can_transceiver(2U, true);
-
-      } else {
-        // B5,B6: disable normal CAN2 mode
-        set_gpio_mode(GPIOB, 5, MODE_INPUT);
-        set_gpio_mode(GPIOB, 6, MODE_INPUT);
-
-        // B12,B13: OBD mode
-        set_gpio_alternate(GPIOB, 12, GPIO_AF9_CAN2);
-        set_gpio_alternate(GPIOB, 13, GPIO_AF9_CAN2);
-        black_enable_can_transceiver(4U, true);
-      }
-      break;
-    default:
-      print("Tried to set unsupported CAN mode: "); puth(mode); print("\n");
-      break;
-  }
-}
-
-static bool black_check_ignition(void){
-  // ignition is checked through harness
-  return harness_check_ignition();
-}
-
-static void black_init(void) {
-  common_init_gpio();
-
-  // A8,A15: normal CAN3 mode
-  set_gpio_alternate(GPIOA, 8, GPIO_AF11_CAN3);
-  set_gpio_alternate(GPIOA, 15, GPIO_AF11_CAN3);
-
-  // GPS OFF
-  set_gpio_output(GPIOC, 5, 0);
-  set_gpio_output(GPIOC, 12, 0);
-
-  // Turn on USB load switch.
-  black_set_usb_load_switch(true);
-}
-
-static void black_init_bootloader(void) {
-  // GPS OFF
-  set_gpio_output(GPIOC, 5, 0);
-  set_gpio_output(GPIOC, 12, 0);
-}
-
-static harness_configuration black_harness_config = {
-  .has_harness = true,
-  .GPIO_SBU1 = GPIOC,
-  .GPIO_SBU2 = GPIOC,
-  .GPIO_relay_SBU1 = GPIOC,
-  .GPIO_relay_SBU2 = GPIOC,
-  .pin_SBU1 = 0,
-  .pin_SBU2 = 3,
-  .pin_relay_SBU1 = 10,
-  .pin_relay_SBU2 = 11,
-  .adc_channel_SBU1 = 10,
-  .adc_channel_SBU2 = 13
-};
-
-board board_black = {
-  .set_bootkick = unused_set_bootkick,
-  .harness_config = &black_harness_config,
-  .has_spi = false,
-  .has_canfd = false,
-  .fan_max_rpm = 0U,
-  .fan_max_pwm = 100U,
-  .avdd_mV = 3300U,
-  .fan_stall_recovery = false,
-  .fan_enable_cooldown_time = 0U,
-  .init = black_init,
-  .init_bootloader = black_init_bootloader,
-  .enable_can_transceiver = black_enable_can_transceiver,
-  .led_GPIO = {GPIOC, GPIOC, GPIOC},
-  .led_pin = {9, 7, 6},
-  .set_can_mode = black_set_can_mode,
-  .check_ignition = black_check_ignition,
-  .read_voltage_mV = white_read_voltage_mV,
-  .read_current_mA = unused_read_current,
-  .set_fan_enabled = unused_set_fan_enabled,
-  .set_ir_power = unused_set_ir_power,
-  .set_siren = unused_set_siren,
-  .read_som_gpio = unused_read_som_gpio,
-  .set_amp_enabled = unused_set_amp_enabled
-};
---FILE---
@@ -54,9 +54,9 @@ struct board {
 // ******************* Definitions ********************
 // These should match the enums in cereal/log.capnp and __init__.py
 #define HW_TYPE_UNKNOWN 0U
-#define HW_TYPE_WHITE_PANDA 1U
+//#define HW_TYPE_WHITE_PANDA 1U
 //#define HW_TYPE_GREY_PANDA 2U
-#define HW_TYPE_BLACK_PANDA 3U
+//#define HW_TYPE_BLACK_PANDA 3U
 //#define HW_TYPE_PEDAL 4U
 //#define HW_TYPE_UNO 5U
 #define HW_TYPE_DOS 6U
@@ -75,9 +75,7 @@ struct board {
 #define CAN_MODE_NORMAL 0U
 #define CAN_MODE_OBD_CAN2 1U
 
-extern struct board board_black;
 extern struct board board_dos;
 extern struct board board_tres;
-extern struct board board_white;
 extern struct board board_cuatro;
 extern struct board board_red;
---FILE---
@@ -79,6 +79,10 @@ static void dos_set_siren(bool enabled){
   set_gpio_output(GPIOC, 12, enabled);
 }
 
+static uint32_t dos_read_voltage_mV(void){
+  return adc_get_mV(12) * 11U;
+}
+
 static bool dos_read_som_gpio (void){
   return (get_gpio_input(GPIOC, 2) != 0);
 }
@@ -143,7 +147,7 @@ board board_dos = {
   .led_pin = {9, 7, 6},
   .set_can_mode = dos_set_can_mode,
   .check_ignition = dos_check_ignition,
-  .read_voltage_mV = white_read_voltage_mV,
+  .read_voltage_mV = dos_read_voltage_mV,
   .read_current_mA = unused_read_current,
   .set_fan_enabled = dos_set_fan_enabled,
   .set_ir_power = dos_set_ir_power,
---FILE---
@@ -1,179 +0,0 @@
-#pragma once
-
-#include "board_declarations.h"
-
-// ///////////////////// //
-// White Panda (STM32F4) //
-// ///////////////////// //
-
-static void white_enable_can_transceiver(uint8_t transceiver, bool enabled) {
-  switch (transceiver){
-    case 1U:
-      set_gpio_output(GPIOC, 1, !enabled);
-      break;
-    case 2U:
-      set_gpio_output(GPIOC, 13, !enabled);
-      break;
-    case 3U:
-      set_gpio_output(GPIOA, 0, !enabled);
-      break;
-    default:
-      break;
-  }
-}
-
-static void white_set_usb_power_mode(uint8_t mode){
-  switch (mode) {
-    case USB_POWER_CLIENT:
-      // B2,A13: set client mode
-      set_gpio_output(GPIOB, 2, 0);
-      set_gpio_output(GPIOA, 13, 1);
-      break;
-    case USB_POWER_CDP:
-      // B2,A13: set CDP mode
-      set_gpio_output(GPIOB, 2, 1);
-      set_gpio_output(GPIOA, 13, 1);
-      break;
-    case USB_POWER_DCP:
-      // B2,A13: set DCP mode on the charger (breaks USB!)
-      set_gpio_output(GPIOB, 2, 0);
-      set_gpio_output(GPIOA, 13, 0);
-      break;
-    default:
-      print("Invalid usb power mode\n");
-      break;
-  }
-}
-
-static void white_set_can_mode(uint8_t mode){
-  if (mode == CAN_MODE_NORMAL) {
-    // B12,B13: disable GMLAN mode
-    set_gpio_mode(GPIOB, 12, MODE_INPUT);
-    set_gpio_mode(GPIOB, 13, MODE_INPUT);
-
-    // B3,B4: disable GMLAN mode
-    set_gpio_mode(GPIOB, 3, MODE_INPUT);
-    set_gpio_mode(GPIOB, 4, MODE_INPUT);
-
-    // B5,B6: normal CAN2 mode
-    set_gpio_alternate(GPIOB, 5, GPIO_AF9_CAN2);
-    set_gpio_alternate(GPIOB, 6, GPIO_AF9_CAN2);
-
-    // A8,A15: normal CAN3 mode
-    set_gpio_alternate(GPIOA, 8, GPIO_AF11_CAN3);
-    set_gpio_alternate(GPIOA, 15, GPIO_AF11_CAN3);
-  }
-}
-
-static uint32_t white_read_voltage_mV(void){
-  return adc_get_mV(12) * 11U;
-}
-
-static uint32_t white_read_current_mA(void){
-  // This isn't in mA, but we're keeping it for backwards compatibility
-  return adc_get_raw(13);
-}
-
-static bool white_check_ignition(void){
-  // ignition is on PA1
-  return !get_gpio_input(GPIOA, 1);
-}
-
-static void white_grey_init(void) {
-  common_init_gpio();
-
-  // C3: current sense
-  set_gpio_mode(GPIOC, 3, MODE_ANALOG);
-
-  // A1: started_alt
-  set_gpio_pullup(GPIOA, 1, PULL_UP);
-
-  // A2, A3: USART 2 for debugging
-  set_gpio_alternate(GPIOA, 2, GPIO_AF7_USART2);
-  set_gpio_alternate(GPIOA, 3, GPIO_AF7_USART2);
-
-  // A4, A5, A6, A7: SPI
-  set_gpio_alternate(GPIOA, 4, GPIO_AF5_SPI1);
-  set_gpio_alternate(GPIOA, 5, GPIO_AF5_SPI1);
-  set_gpio_alternate(GPIOA, 6, GPIO_AF5_SPI1);
-  set_gpio_alternate(GPIOA, 7, GPIO_AF5_SPI1);
-
-  // B12: GMLAN, ignition sense, pull up
-  set_gpio_pullup(GPIOB, 12, PULL_UP);
-
-  /* GMLAN mode pins:
-      M0(B15)  M1(B14)  mode
-      =======================
-      0        0        sleep
-      1        0        100kbit
-      0        1        high voltage wakeup
-      1        1        33kbit (normal)
-  */
-  set_gpio_output(GPIOB, 14, 0);
-  set_gpio_output(GPIOB, 15, 0);
-
-  // B7: K-line enable
-  set_gpio_output(GPIOB, 7, 1);
-
-  // C12, D2: Setup K-line (UART5)
-  set_gpio_alternate(GPIOC, 12, GPIO_AF8_UART5);
-  set_gpio_alternate(GPIOD, 2, GPIO_AF8_UART5);
-  set_gpio_pullup(GPIOD, 2, PULL_UP);
-
-  // L-line enable
-  set_gpio_output(GPIOA, 14, 1);
-
-  // C10, C11: L-Line setup (USART3)
-  set_gpio_alternate(GPIOC, 10, GPIO_AF7_USART3);
-  set_gpio_alternate(GPIOC, 11, GPIO_AF7_USART3);
-  set_gpio_pullup(GPIOC, 11, PULL_UP);
-
-  // Init usb power mode
-  // Init in CDP mode only if panda is powered by 12V.
-  // Otherwise a PC would not be able to flash a standalone panda
-  if (white_read_voltage_mV() > 8000U) {  // 8V threshold
-    white_set_usb_power_mode(USB_POWER_CDP);
-  } else {
-    white_set_usb_power_mode(USB_POWER_CLIENT);
-  }
-
-  // ESP/GPS off
-  set_gpio_output(GPIOC, 5, 0);
-  set_gpio_output(GPIOC, 14, 0);
-}
-
-static void white_grey_init_bootloader(void) {
-  // ESP/GPS off
-  set_gpio_output(GPIOC, 5, 0);
-  set_gpio_output(GPIOC, 14, 0);
-}
-
-static harness_configuration white_harness_config = {
-  .has_harness = false
-};
-
-board board_white = {
-  .set_bootkick = unused_set_bootkick,
-  .harness_config = &white_harness_config,
-  .has_spi = false,
-  .has_canfd = false,
-  .fan_max_rpm = 0U,
-  .fan_max_pwm = 100U,
-  .avdd_mV = 3300U,
-  .fan_stall_recovery = false,
-  .fan_enable_cooldown_time = 0U,
-  .init = white_grey_init,
-  .init_bootloader = white_grey_init_bootloader,
-  .enable_can_transceiver = white_enable_can_transceiver,
-  .led_GPIO = {GPIOC, GPIOC, GPIOC},
-  .led_pin = {9, 7, 6},
-  .set_can_mode = white_set_can_mode,
-  .check_ignition = white_check_ignition,
-  .read_voltage_mV = white_read_voltage_mV,
-  .read_current_mA = white_read_current_mA,
-  .set_fan_enabled = unused_set_fan_enabled,
-  .set_ir_power = unused_set_ir_power,
-  .set_siren = unused_set_siren,
-  .read_som_gpio = unused_read_som_gpio,
-  .set_amp_enabled = unused_set_amp_enabled
-};
---FILE---
@@ -10,8 +10,6 @@
 #include "drivers/fan.h"
 #include "stm32f4/llfan.h"
 #include "drivers/clock_source.h"
-#include "boards/white.h"
-#include "boards/black.h"
 #include "boards/dos.h"
 
 // Unused functions on F4
@@ -25,15 +23,13 @@ void detect_board_type(void) {
     hw_type = HW_TYPE_DOS;
     current_board = &board_dos;
   } else if((detect_with_pull(GPIOA, 4, PULL_DOWN)) || (detect_with_pull(GPIOA, 5, PULL_DOWN)) || (detect_with_pull(GPIOA, 6, PULL_DOWN)) || (detect_with_pull(GPIOA, 7, PULL_DOWN))){
-    hw_type = HW_TYPE_WHITE_PANDA;
-    current_board = &board_white;
+    // white is deprecated
   } else if(detect_with_pull(GPIOA, 13, PULL_DOWN)) { // Rev AB deprecated, so no pullup means black. In REV C, A13 is pulled up to 5V with a 10K
     // grey is deprecated
   } else if(!detect_with_pull(GPIOB, 15, PULL_UP)) {
     // uno is deprecated
   } else {
-    hw_type = HW_TYPE_BLACK_PANDA;
-    current_board = &board_black;
+    // black is deprecated
   }
 
   // Return A13 to the alt mode to fix SWD
---FILE---
@@ -1,157 +0,0 @@
-#!/usr/bin/env python3
-
-# Loopback test between black panda (+ harness and power) and white/grey panda
-# Tests all buses, including OBD CAN, which is on the same bus as CAN0 in this test.
-# To be sure, the test should be run with both harness orientations
-
-
-import os
-import time
-import random
-import argparse
-from opendbc.car.structs import CarParams
-from panda import Panda
-
-def get_test_string():
-  return b"test" + os.urandom(10)
-
-counter = 0
-nonzero_bus_errors = 0
-zero_bus_errors = 0
-content_errors = 0
-
-def run_test(sleep_duration):
-  global counter
-
-  pandas = Panda.list()
-  print(pandas)
-
-  # make sure two pandas are connected
-  if len(pandas) != 2:
-    raise Exception("Connect white/grey and black panda to run this test!")
-
-  # connect
-  pandas[0] = Panda(pandas[0])
-  pandas[1] = Panda(pandas[1])
-
-  black_panda = None
-  other_panda = None
-
-  # find out which one is black
-  if pandas[0].is_black() and not pandas[1].is_black():
-    black_panda = pandas[0]
-    other_panda = pandas[1]
-  elif not pandas[0].is_black() and pandas[1].is_black():
-    black_panda = pandas[1]
-    other_panda = pandas[0]
-  else:
-    raise Exception("Connect white/grey and black panda to run this test!")
-
-  # disable safety modes
-  black_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-  other_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-
-  # test health packet
-  print("black panda health", black_panda.health())
-  print("other panda health", other_panda.health())
-
-  # test black -> other
-  while True:
-    test_buses(black_panda, other_panda, True, [(0, False, [0]), (1, False, [1]), (2, False, [2]), (1, True, [0])], sleep_duration)
-    test_buses(black_panda, other_panda, False, [(0, False, [0]), (1, False, [1]), (2, False, [2]), (0, True, [0, 1])], sleep_duration)
-    counter += 1
-    print("Number of cycles:", counter, "Non-zero bus errors:", nonzero_bus_errors, "Zero bus errors:", zero_bus_errors, "Content errors:", content_errors)
-
-    # Toggle relay
-    black_panda.set_safety_mode(CarParams.SafetyModel.silent)
-    time.sleep(1)
-    black_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-    time.sleep(1)
-
-
-def test_buses(black_panda, other_panda, direction, test_array, sleep_duration):
-  global nonzero_bus_errors, zero_bus_errors, content_errors
-
-  if direction:
-    print("***************** TESTING (BLACK --> OTHER) *****************")
-  else:
-    print("***************** TESTING (OTHER --> BLACK) *****************")
-
-  for send_bus, obd, recv_buses in test_array:
-    black_panda.send_heartbeat()
-    other_panda.send_heartbeat()
-    print("\ntest can: ", send_bus, " OBD: ", obd)
-
-    # set OBD on black panda
-    black_panda.set_obd(True if obd else None)
-
-    # clear and flush
-    if direction:
-      black_panda.can_clear(send_bus)
-    else:
-      other_panda.can_clear(send_bus)
-
-    for recv_bus in recv_buses:
-      if direction:
-        other_panda.can_clear(recv_bus)
-      else:
-        black_panda.can_clear(recv_bus)
-
-    black_panda.can_recv()
-    other_panda.can_recv()
-
-    # send the characters
-    at = random.randint(1, 2000)
-    st = get_test_string()[0:8]
-    if direction:
-      black_panda.can_send(at, st, send_bus)
-    else:
-      other_panda.can_send(at, st, send_bus)
-    time.sleep(0.1)
-
-    # check for receive
-    if direction:
-      _ = black_panda.can_recv()  # can echo
-      cans_loop = other_panda.can_recv()
-    else:
-      _ = other_panda.can_recv()  # can echo
-      cans_loop = black_panda.can_recv()
-
-    loop_buses = []
-    for loop in cans_loop:
-      if (loop[0] != at) or (loop[1] != st):
-        content_errors += 1
-
-      print("  Loop on bus", str(loop[2]))
-      loop_buses.append(loop[2])
-    if len(cans_loop) == 0:
-      print("  No loop")
-      assert not os.getenv("NOASSERT")
-
-    # test loop buses
-    recv_buses.sort()
-    loop_buses.sort()
-    if(recv_buses != loop_buses):
-      if len(loop_buses) == 0:
-        zero_bus_errors += 1
-      else:
-        nonzero_bus_errors += 1
-      assert not os.getenv("NOASSERT")
-    else:
-      print("  TEST PASSED")
-
-    time.sleep(sleep_duration)
-  print("\n")
-
-if __name__ == "__main__":
-  parser = argparse.ArgumentParser()
-  parser.add_argument("-n", type=int, help="Number of test iterations to run")
-  parser.add_argument("-sleep", type=int, help="Sleep time between tests", default=0)
-  args = parser.parse_args()
-
-  if args.n is None:
-    while True:
-      run_test(sleep_duration=args.sleep)
-  else:
-    for _ in range(args.n):
-      run_test(sleep_duration=args.sleep)
---FILE---
@@ -1,165 +0,0 @@
-#!/usr/bin/env python3
-
-# Loopback test between black panda (+ harness and power) and white/grey panda
-# Tests all buses, including OBD CAN, which is on the same bus as CAN0 in this test.
-# To be sure, the test should be run with both harness orientations
-
-
-import os
-import time
-import random
-import argparse
-
-from opendbc.car.structs import CarParams
-from panda import Panda
-
-def get_test_string():
-  return b"test" + os.urandom(10)
-
-counter = 0
-nonzero_bus_errors = 0
-zero_bus_errors = 0
-content_errors = 0
-
-def run_test(sleep_duration):
-  global counter
-
-  pandas = Panda.list()
-  print(pandas)
-
-  # make sure two pandas are connected
-  if len(pandas) != 2:
-    raise Exception("Connect white/grey and black panda to run this test!")
-
-  # connect
-  pandas[0] = Panda(pandas[0])
-  pandas[1] = Panda(pandas[1])
-
-  black_panda = None
-  other_panda = None
-
-  # find out which one is black
-  if pandas[0].is_black() and not pandas[1].is_black():
-    black_panda = pandas[0]
-    other_panda = pandas[1]
-  elif not pandas[0].is_black() and pandas[1].is_black():
-    black_panda = pandas[1]
-    other_panda = pandas[0]
-  else:
-    raise Exception("Connect white/grey and black panda to run this test!")
-
-  # disable safety modes
-  black_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-  other_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-
-  # test health packet
-  print("black panda health", black_panda.health())
-  print("other panda health", other_panda.health())
-
-  # test black -> other
-  start_time = time.time()
-  temp_start_time = start_time
-  while True:
-    test_buses(black_panda, other_panda, True, [(0, False, [0]), (1, False, [1]), (2, False, [2]), (1, True, [0])], sleep_duration)
-    test_buses(black_panda, other_panda, False, [(0, False, [0]), (1, False, [1]), (2, False, [2]), (0, True, [0, 1])], sleep_duration)
-    counter += 1
-
-    runtime = time.time() - start_time
-    print("Number of cycles:", counter, "Non-zero bus errors:", nonzero_bus_errors, "Zero bus errors:", zero_bus_errors,
-          "Content errors:", content_errors, "Runtime: ", runtime)
-
-    if (time.time() - temp_start_time) > 3600 * 6:
-      # Toggle relay
-      black_panda.set_safety_mode(CarParams.SafetyModel.silent)
-      time.sleep(1)
-      black_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-      time.sleep(1)
-      temp_start_time = time.time()
-
-
-def test_buses(black_panda, other_panda, direction, test_array, sleep_duration):
-  global nonzero_bus_errors, zero_bus_errors, content_errors
-
-  if direction:
-    print("***************** TESTING (BLACK --> OTHER) *****************")
-  else:
-    print("***************** TESTING (OTHER --> BLACK) *****************")
-
-  for send_bus, obd, recv_buses in test_array:
-    black_panda.send_heartbeat()
-    other_panda.send_heartbeat()
-    print("\ntest can: ", send_bus, " OBD: ", obd)
-
-    # set OBD on black panda
-    black_panda.set_obd(True if obd else None)
-
-    # clear and flush
-    if direction:
-      black_panda.can_clear(send_bus)
-    else:
-      other_panda.can_clear(send_bus)
-
-    for recv_bus in recv_buses:
-      if direction:
-        other_panda.can_clear(recv_bus)
-      else:
-        black_panda.can_clear(recv_bus)
-
-    black_panda.can_recv()
-    other_panda.can_recv()
-
-    # send the characters
-    at = random.randint(1, 2000)
-    st = get_test_string()[0:8]
-    if direction:
-      black_panda.can_send(at, st, send_bus)
-    else:
-      other_panda.can_send(at, st, send_bus)
-    time.sleep(0.1)
-
-    # check for receive
-    if direction:
-      _ = black_panda.can_recv()  # cans echo
-      cans_loop = other_panda.can_recv()
-    else:
-      _ = other_panda.can_recv()  # cans echo
-      cans_loop = black_panda.can_recv()
-
-    loop_buses = []
-    for loop in cans_loop:
-      if (loop[0] != at) or (loop[1] != st):
-        content_errors += 1
-
-      print("  Loop on bus", str(loop[2]))
-      loop_buses.append(loop[2])
-    if len(cans_loop) == 0:
-      print("  No loop")
-      assert os.getenv("NOASSERT")
-
-    # test loop buses
-    recv_buses.sort()
-    loop_buses.sort()
-    if(recv_buses != loop_buses):
-      if len(loop_buses) == 0:
-        zero_bus_errors += 1
-      else:
-        nonzero_bus_errors += 1
-      assert os.getenv("NOASSERT")
-    else:
-      print("  TEST PASSED")
-
-    time.sleep(sleep_duration)
-  print("\n")
-
-if __name__ == "__main__":
-  parser = argparse.ArgumentParser()
-  parser.add_argument("-n", type=int, help="Number of test iterations to run")
-  parser.add_argument("-sleep", type=int, help="Sleep time between tests", default=0)
-  args = parser.parse_args()
-
-  if args.n is None:
-    while True:
-      run_test(sleep_duration=args.sleep)
-  else:
-    for _ in range(args.n):
-      run_test(sleep_duration=args.sleep)
---FILE---
@@ -1,136 +0,0 @@
-#!/usr/bin/env python3
-
-# Relay test with loopback between black panda (+ harness and power) and white/grey panda
-# Tests the relay switching multiple times / second by looking at the buses on which loop occurs.
-
-
-import os
-import time
-import random
-import argparse
-
-from opendbc.car.structs import CarParams
-from panda import Panda
-
-def get_test_string():
-  return b"test" + os.urandom(10)
-
-counter = 0
-open_errors = 0
-closed_errors = 0
-content_errors = 0
-
-def run_test(sleep_duration):
-  global counter, open_errors, closed_errors
-
-  pandas = Panda.list()
-  print(pandas)
-
-  # make sure two pandas are connected
-  if len(pandas) != 2:
-    raise Exception("Connect white/grey and black panda to run this test!")
-
-  # connect
-  pandas[0] = Panda(pandas[0])
-  pandas[1] = Panda(pandas[1])
-
-  # find out which one is black
-  type0 = pandas[0].get_type()
-  type1 = pandas[1].get_type()
-
-  black_panda = None
-  other_panda = None
-
-  if type0 == "\x03" and type1 != "\x03":
-    black_panda = pandas[0]
-    other_panda = pandas[1]
-  elif type0 != "\x03" and type1 == "\x03":
-    black_panda = pandas[1]
-    other_panda = pandas[0]
-  else:
-    raise Exception("Connect white/grey and black panda to run this test!")
-
-  # disable safety modes
-  black_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-  other_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-
-  # test health packet
-  print("black panda health", black_panda.health())
-  print("other panda health", other_panda.health())
-
-  # test black -> other
-  while True:
-    # Switch on relay
-    black_panda.set_safety_mode(CarParams.SafetyModel.allOutput)
-    time.sleep(0.05)
-
-    if not test_buses(black_panda, other_panda, (0, False, [0])):
-      open_errors += 1
-      raise Exception("Open error")
-
-    # Switch off relay
-    black_panda.set_safety_mode(CarParams.SafetyModel.silent)
-    time.sleep(0.05)
-
-    if not test_buses(black_panda, other_panda, (0, False, [0, 2])):
-      closed_errors += 1
-      raise Exception("Close error")
-
-    counter += 1
-    print("Number of cycles:", counter, "Open errors:", open_errors, "Closed errors:", closed_errors, "Content errors:", content_errors)
-
-def test_buses(black_panda, other_panda, test_obj):
-  global content_errors
-  send_bus, obd, recv_buses = test_obj
-
-  black_panda.send_heartbeat()
-  other_panda.send_heartbeat()
-
-  # Set OBD on send panda
-  other_panda.set_obd(True if obd else None)
-
-  # clear and flush
-  other_panda.can_clear(send_bus)
-
-  for recv_bus in recv_buses:
-    black_panda.can_clear(recv_bus)
-
-  black_panda.can_recv()
-  other_panda.can_recv()
-
-  # send the characters
-  at = random.randint(1, 2000)
-  st = get_test_string()[0:8]
-  other_panda.can_send(at, st, send_bus)
-  time.sleep(0.05)
-
-  # check for receive
-  _ = other_panda.can_recv()  # can echo
-  cans_loop = black_panda.can_recv()
-
-  loop_buses = []
-  for loop in cans_loop:
-    if (loop[0] != at) or (loop[1] != st):
-      content_errors += 1
-    loop_buses.append(loop[2])
-
-  # test loop buses
-  recv_buses.sort()
-  loop_buses.sort()
-  if(recv_buses != loop_buses):
-    return False
-  else:
-    return True
-
-if __name__ == "__main__":
-  parser = argparse.ArgumentParser()
-  parser.add_argument("-n", type=int, help="Number of test iterations to run")
-  parser.add_argument("-sleep", type=int, help="Sleep time between tests", default=0)
-  args = parser.parse_args()
-
-  if args.n is None:
-    while True:
-      run_test(sleep_duration=args.sleep)
-  else:
-    for _ in range(args.n):
-      run_test(sleep_duration=args.sleep)
---FILE---
@@ -26,8 +26,8 @@
 
 class PandaGroup:
   H7 = (Panda.HW_TYPE_RED_PANDA, Panda.HW_TYPE_RED_PANDA_V2, Panda.HW_TYPE_TRES)
-  GEN2 = (Panda.HW_TYPE_BLACK_PANDA, Panda.HW_TYPE_UNO, Panda.HW_TYPE_DOS) + H7
-  TESTED = (Panda.HW_TYPE_WHITE_PANDA, Panda.HW_TYPE_BLACK_PANDA, Panda.HW_TYPE_RED_PANDA, Panda.HW_TYPE_RED_PANDA_V2, Panda.HW_TYPE_UNO)
+  GEN2 = (Panda.HW_TYPE_UNO, Panda.HW_TYPE_DOS) + H7
+  TESTED = (Panda.HW_TYPE_RED_PANDA, Panda.HW_TYPE_RED_PANDA_V2, Panda.HW_TYPE_UNO)
 
 if HW_TYPES is not None:
   PandaGroup.TESTED = [bytes([int(x), ]) for x in HW_TYPES.strip().split(",")] # type: ignore
---FILE---
@@ -7,7 +7,7 @@ void adc_init(void) {
   register_set(&(ADC1->SMPR1), ADC_SMPR1_SMP12 | ADC_SMPR1_SMP13, 0x7FFFFFFU);
 }
 
-uint16_t adc_get_raw(uint8_t channel) {
+static uint16_t adc_get_raw(uint8_t channel) {
   // Select channel
   register_set(&(ADC1->JSQR), ((uint32_t) channel << 15U), 0x3FFFFFU);
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title states deprecating white and black pandas, which matches the code removing board files, commenting out hardware type definitions, and removing related test scripts.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code correctly deprecates white and black panda boards by removing their implementation files, commenting out hardware type constants, updating board detection logic, and removing test scripts specific to these boards.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR title accurately describes the deprecation work, with code changes removing board implementations and related test infrastructure.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
