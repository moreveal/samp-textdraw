// =============================================================================
// Auto-generated SA:MP 0.3.7-R5 / open.mp UI: MKIT
// Global TDs: 79 | Player TDs: 11 | Font4/5 Slots: 73/200
// DO NOT EDIT BY HAND — regenerate via `python scripts/td.py build`
// =============================================================================

#if defined _INC_MKIT_GEN
    #endinput
#endif
#define _INC_MKIT_GEN

#include "td_ui.inc"

#if !defined _TD_BOOL
    #if defined _INC_open_mp
        #define _TD_BOOL(%0) (bool:(%0))
    #else
        #define _TD_BOOL(%0) (%0)
    #endif
#endif

#define G_MKIT_TD_MKIT_WIN_BD_TL (0)
#define G_MKIT_TD_MKIT_WIN_BD_TR (1)
#define G_MKIT_TD_MKIT_WIN_BD_BL (2)
#define G_MKIT_TD_MKIT_WIN_BD_BR (3)
#define G_MKIT_TD_MKIT_WIN_BD_H (4)
#define G_MKIT_TD_MKIT_WIN_BD_V (5)
#define G_MKIT_TD_MKIT_WIN_BG_TL (6)
#define G_MKIT_TD_MKIT_WIN_BG_TR (7)
#define G_MKIT_TD_MKIT_WIN_BG_BL (8)
#define G_MKIT_TD_MKIT_WIN_BG_BR (9)
#define G_MKIT_TD_MKIT_WIN_BG_H (10)
#define G_MKIT_TD_MKIT_WIN_BG_V (11)
#define G_MKIT_TD_MKIT_HDR_TAB_TL (12)
#define G_MKIT_TD_MKIT_HDR_TAB_TR (13)
#define G_MKIT_TD_MKIT_HDR_TAB_BL (14)
#define G_MKIT_TD_MKIT_HDR_TAB_BR (15)
#define G_MKIT_TD_MKIT_HDR_TAB_H (16)
#define G_MKIT_TD_MKIT_HDR_TAB_V (17)
#define G_MKIT_TD_MKIT_HAT_1 (18)
#define G_MKIT_TD_MKIT_HAT_2 (19)
#define G_MKIT_TD_MKIT_HAT_3 (20)
#define G_MKIT_TD_MKIT_HAT_B (21)
#define G_MKIT_TD_MKIT_TTL_1 (22)
#define G_MKIT_TD_MKIT_TTL_2 (23)
#define G_MKIT_TD_MKIT_TTL_U (24)
#define G_MKIT_TD_MKIT_ORN_TR1_0 (25)
#define G_MKIT_TD_MKIT_ORN_TR1_1 (26)
#define G_MKIT_TD_MKIT_ORN_TR1_2 (27)
#define G_MKIT_TD_MKIT_ORN_TR1_3 (28)
#define G_MKIT_TD_MKIT_ORN_TR1_4 (29)
#define G_MKIT_TD_MKIT_ORN_TR1_5 (30)
#define G_MKIT_TD_MKIT_ORN_TR2_0 (31)
#define G_MKIT_TD_MKIT_ORN_TR2_1 (32)
#define G_MKIT_TD_MKIT_ORN_TR2_2 (33)
#define G_MKIT_TD_MKIT_ORN_TR2_3 (34)
#define G_MKIT_TD_MKIT_ORN_TR2_4 (35)
#define G_MKIT_TD_MKIT_ORN_BL1_0 (36)
#define G_MKIT_TD_MKIT_ORN_BL1_1 (37)
#define G_MKIT_TD_MKIT_ORN_BL1_2 (38)
#define G_MKIT_TD_MKIT_ORN_BL1_3 (39)
#define G_MKIT_TD_MKIT_ORN_BL1_4 (40)
#define G_MKIT_TD_MKIT_ORN_BL2_0 (41)
#define G_MKIT_TD_MKIT_ORN_BL2_1 (42)
#define G_MKIT_TD_MKIT_ORN_BL2_2 (43)
#define G_MKIT_TD_MKIT_ORN_BL2_3 (44)
#define G_MKIT_TD_MKIT_C1_BD_TL (45)
#define G_MKIT_TD_MKIT_C1_BD_TR (46)
#define G_MKIT_TD_MKIT_C1_BD_BL (47)
#define G_MKIT_TD_MKIT_C1_BD_BR (48)
#define G_MKIT_TD_MKIT_C1_BD_H (49)
#define G_MKIT_TD_MKIT_C1_BD_V (50)
#define G_MKIT_TD_MKIT_C1_BG_TL (51)
#define G_MKIT_TD_MKIT_C1_BG_TR (52)
#define G_MKIT_TD_MKIT_C1_BG_BL (53)
#define G_MKIT_TD_MKIT_C1_BG_BR (54)
#define G_MKIT_TD_MKIT_C1_BG_H (55)
#define G_MKIT_TD_MKIT_C1_BG_V (56)
#define G_MKIT_TD_MKIT_C1_MOD (57)
#define G_MKIT_TD_MKIT_C1_ARR (58)
#define G_MKIT_TD_MKIT_C2_BG (59)
#define G_MKIT_TD_MKIT_C2_MOD (60)
#define G_MKIT_TD_MKIT_C3_BG (61)
#define G_MKIT_TD_MKIT_C3_MOD (62)
#define G_MKIT_TD_MKIT_C4_BG (63)
#define G_MKIT_TD_MKIT_C4_MOD (64)
#define G_MKIT_TD_MKIT_DET_BG (65)
#define G_MKIT_TD_MKIT_DET_SP (66)
#define G_MKIT_TD_MKIT_SEL_BD_L (67)
#define G_MKIT_TD_MKIT_SEL_BD_R (68)
#define G_MKIT_TD_MKIT_SEL_BD_CORE (69)
#define G_MKIT_TD_MKIT_SEL_BG_L (70)
#define G_MKIT_TD_MKIT_SEL_BG_R (71)
#define G_MKIT_TD_MKIT_SEL_BG_CORE (72)
#define G_MKIT_TD_MKIT_CLS_BD_L (73)
#define G_MKIT_TD_MKIT_CLS_BD_R (74)
#define G_MKIT_TD_MKIT_CLS_BD_CORE (75)
#define G_MKIT_TD_MKIT_CLS_BG_L (76)
#define G_MKIT_TD_MKIT_CLS_BG_R (77)
#define G_MKIT_TD_MKIT_CLS_BG_CORE (78)
#define E_MKIT_GTD_COUNT (79)
static Text:g_MKIT_TD[E_MKIT_GTD_COUNT] = {Text:INVALID_TEXT_DRAW, ...};

#define P_MKIT_TD_MKIT_BTN_D1_LBL (0)
#define P_MKIT_TD_MKIT_BTN_D2_LBL (1)
#define P_MKIT_TD_MKIT_BTN_D3_LBL (2)
#define P_MKIT_TD_MKIT_BTN_D4_LBL (3)
#define P_MKIT_TD_MKIT_DET_MOD (4)
#define P_MKIT_TD_MKIT_DET_NM (5)
#define P_MKIT_TD_MKIT_DET_D1 (6)
#define P_MKIT_TD_MKIT_DET_D2 (7)
#define P_MKIT_TD_MKIT_DET_HP (8)
#define P_MKIT_TD_MKIT_BTN_SEL_LBL (9)
#define P_MKIT_TD_MKIT_BTN_CLS_LBL (10)
#define E_MKIT_PTD_COUNT (11)
static PlayerText:g_MKIT_PTD[MAX_PLAYERS][E_MKIT_PTD_COUNT];

static bool:g_MKIT_Open[MAX_PLAYERS];
static g_MKIT_ScreenId = TDUI_INVALID_SCREEN;

stock MKIT_InitGlobal()
{
    g_MKIT_ScreenId = TDUI_RegisterScreen("MKIT_Hide");
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL] = TextDrawCreate(105.12, 79.92, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 29.77, 37.04);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 0x383028FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR] = TextDrawCreate(505.12, 79.92, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 29.77, 37.04);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 0x383028FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_TR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL] = TextDrawCreate(105.12, 333.03, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 29.77, 37.04);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 0x383028FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR] = TextDrawCreate(505.12, 333.03, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 29.77, 37.04);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 0x383028FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_BR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H] = TextDrawCreate(110.00, 98.19, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 420.00, 253.61);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 0x383028FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_H], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V] = TextDrawCreate(119.75, 86.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 400.50, 278.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 0x383028FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BD_V], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL] = TextDrawCreate(107.60, 82.53, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 26.79, 33.34);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR] = TextDrawCreate(505.60, 82.53, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 26.79, 33.34);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_TR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL] = TextDrawCreate(107.60, 334.13, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 26.79, 33.34);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR] = TextDrawCreate(505.60, 334.13, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 26.79, 33.34);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_BR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H] = TextDrawCreate(112.00, 98.95, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 416.00, 252.10);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_H], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V] = TextDrawCreate(120.75, 88.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 398.50, 274.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_WIN_BG_V], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL] = TextDrawCreate(138.09, 49.14, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 23.81, 29.64);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR] = TextDrawCreate(318.09, 49.14, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 23.81, 29.64);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_TR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL] = TextDrawCreate(138.09, 75.23, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 23.81, 29.64);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR] = TextDrawCreate(318.09, 75.23, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 23.81, 29.64);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_BR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H] = TextDrawCreate(142.00, 63.71, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 196.00, 26.59);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_H], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V] = TextDrawCreate(149.75, 54.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 180.50, 46.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 0x141210FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HDR_TAB_V], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1] = TextDrawCreate(140.00, 46.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 16.00, 19.91);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_1], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2] = TextDrawCreate(150.00, 43.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 18.00, 22.40);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_2], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3] = TextDrawCreate(161.00, 47.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 15.00, 18.67);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_3], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B] = TextDrawCreate(147.00, 60.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 22.00, 6.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 0xE5E7EBFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_HAT_B], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1] = TextDrawCreate(176.00, 56.00, "\x96;o\x9E;\x9A;a\xA2;cka\xAC;");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 0.420, 1.850);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 620.00, 0.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 1);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_1], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2] = TextDrawCreate(266.00, 80.00, "kyx\xAE;\xAC;");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 0.360, 1.650);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 620.00, 0.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 0xF5A623FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 1);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_2], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U] = TextDrawCreate(270.00, 100.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 56.00, 1.60);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 0xF5A623FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_TTL_U], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0] = TextDrawCreate(438.00, 94.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_0], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1] = TextDrawCreate(449.00, 94.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_1], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2] = TextDrawCreate(460.00, 94.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_2], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3] = TextDrawCreate(471.00, 94.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_3], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4] = TextDrawCreate(482.00, 94.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_4], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5] = TextDrawCreate(493.00, 94.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR1_5], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0] = TextDrawCreate(444.00, 101.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_0], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1] = TextDrawCreate(455.00, 101.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_1], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2] = TextDrawCreate(466.00, 101.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_2], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3] = TextDrawCreate(477.00, 101.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_3], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4] = TextDrawCreate(488.00, 101.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_TR2_4], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0] = TextDrawCreate(122.00, 336.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_0], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1] = TextDrawCreate(133.00, 336.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_1], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2] = TextDrawCreate(144.00, 336.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_2], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3] = TextDrawCreate(155.00, 336.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_3], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4] = TextDrawCreate(166.00, 336.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 0x6E5A42FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL1_4], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0] = TextDrawCreate(128.00, 343.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_0], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1] = TextDrawCreate(139.00, 343.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_1], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2] = TextDrawCreate(150.00, 343.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_2], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3] = TextDrawCreate(161.00, 343.00, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 5.00, 6.22);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 0x584835FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_ORN_BL2_3], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL] = TextDrawCreate(122.07, 123.35, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 17.86, 22.23);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR] = TextDrawCreate(294.07, 123.35, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 17.86, 22.23);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_TR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL] = TextDrawCreate(122.07, 150.42, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 17.86, 22.23);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR] = TextDrawCreate(294.07, 150.42, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 17.86, 22.23);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_BR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H] = TextDrawCreate(125.00, 134.22, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 184.00, 27.57);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_H], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V] = TextDrawCreate(130.75, 127.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 172.50, 42.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BD_V], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL] = TextDrawCreate(124.06, 125.46, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 14.88, 18.52);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 0x2C1F0EFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR] = TextDrawCreate(295.06, 125.46, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 14.88, 18.52);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 0x2C1F0EFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_TR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL] = TextDrawCreate(124.06, 152.02, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 14.88, 18.52);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 0x2C1F0EFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BL], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR] = TextDrawCreate(295.06, 152.02, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 14.88, 18.52);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 0x2C1F0EFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_BR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H] = TextDrawCreate(126.50, 134.47, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 181.00, 27.06);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 0x2C1F0EFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_H], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V] = TextDrawCreate(131.25, 128.50, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 171.50, 39.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 0x2C1F0EFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_BG_V], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD] = TextDrawCreate(135.00, 129.00, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 5);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 32.00, 39.82);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], 2880);
    TextDrawSetPreviewRot(g_MKIT_TD[G_MKIT_TD_MKIT_C1_MOD], -45.00, 0.00, -30.00, 1.05);
    g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR] = TextDrawCreate(296.00, 143.00, "~>~");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 0.200, 0.900);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 0.00, 300.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 2);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 0xF5A623FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], 0x000000CC);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C1_ARR], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG] = TextDrawCreate(128.00, 177.49, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 0.000, 3.891);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 306.00, 0.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 0x00000000);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], _TD_BOOL(1));
    TextDrawUseBox(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], _TD_BOOL(1));
    TextDrawBoxColor(g_MKIT_TD[G_MKIT_TD_MKIT_C2_BG], 0x1E1B18FF);
    g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD] = TextDrawCreate(135.00, 176.00, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 5);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 32.00, 39.82);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 2702);
    TextDrawSetPreviewRot(g_MKIT_TD[G_MKIT_TD_MKIT_C2_MOD], 0.00, 0.00, -90.00, 1.00);
    g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG] = TextDrawCreate(128.00, 223.49, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 0.000, 3.891);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 306.00, 0.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 0x00000000);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], _TD_BOOL(1));
    TextDrawUseBox(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], _TD_BOOL(1));
    TextDrawBoxColor(g_MKIT_TD[G_MKIT_TD_MKIT_C3_BG], 0x1E1B18FF);
    g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD] = TextDrawCreate(135.00, 222.00, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 5);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 32.00, 39.82);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], 19582);
    TextDrawSetPreviewRot(g_MKIT_TD[G_MKIT_TD_MKIT_C3_MOD], -55.00, 0.00, -35.00, 1.00);
    g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG] = TextDrawCreate(128.00, 269.49, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 0.000, 3.891);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 306.00, 0.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 0x00000000);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], _TD_BOOL(1));
    TextDrawUseBox(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], _TD_BOOL(1));
    TextDrawBoxColor(g_MKIT_TD[G_MKIT_TD_MKIT_C4_BG], 0x1E1B18FF);
    g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD] = TextDrawCreate(135.00, 268.00, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 5);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 32.00, 39.82);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 0xFFFFFFFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], 2769);
    TextDrawSetPreviewRot(g_MKIT_TD[G_MKIT_TD_MKIT_C4_MOD], -25.00, 0.00, -135.00, 1.00);
    g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG] = TextDrawCreate(322.00, 129.49, "_");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 1);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 0.000, 20.336);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 514.00, 0.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 0x00000000);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], _TD_BOOL(1));
    TextDrawUseBox(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], _TD_BOOL(1));
    TextDrawBoxColor(g_MKIT_TD[G_MKIT_TD_MKIT_DET_BG], 0x1A1714FF);
    g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP] = TextDrawCreate(334.00, 282.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 168.00, 1.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 0x332E29FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_DET_SP], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L] = TextDrawCreate(240.51, 325.16, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 33.49, 41.67);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_L], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R] = TextDrawCreate(334.01, 325.16, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 33.49, 41.67);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_R], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE] = TextDrawCreate(257.00, 332.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 94.00, 28.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 0xE59A1AFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BD_CORE], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L] = TextDrawCreate(243.29, 328.14, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 28.70, 35.72);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 0x261E14FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_L], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R] = TextDrawCreate(336.00, 328.14, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 28.70, 35.72);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 0x261E14FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_R], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE] = TextDrawCreate(257.39, 334.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 93.21, 24.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 0x261E14FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_SEL_BG_CORE], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L] = TextDrawCreate(369.29, 328.14, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 28.70, 35.72);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 0x4A443DFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_L], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R] = TextDrawCreate(426.00, 328.14, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 28.70, 35.72);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 0x4A443DFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_R], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE] = TextDrawCreate(383.39, 334.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 57.21, 24.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 0x4A443DFF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BD_CORE], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L] = TextDrawCreate(372.08, 331.12, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 23.92, 29.77);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 0x1B1917FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_L], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R] = TextDrawCreate(428.00, 331.12, "LD_BEAT:chit");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 23.92, 29.77);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 0x1B1917FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], 0x000000FF);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_R], _TD_BOOL(1));
    g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE] = TextDrawCreate(383.79, 336.00, "LD_SPAC:white");
    TextDrawFont(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 4);
    TextDrawLetterSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 0.250, 1.000);
    TextDrawTextSize(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 56.43, 20.00);
    TextDrawAlignment(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 1);
    TextDrawColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 0x1B1917FF);
    TextDrawSetOutline(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 0);
    TextDrawSetShadow(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 0);
    TextDrawBackgroundColor(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], 0x00000000);
    TextDrawSetProportional(g_MKIT_TD[G_MKIT_TD_MKIT_CLS_BG_CORE], _TD_BOOL(1));
    return 1;
}

stock MKIT_ExitGlobal()
{
    for (new i = 0; i < E_MKIT_GTD_COUNT; i++) {
        if (g_MKIT_TD[i] != Text:INVALID_TEXT_DRAW) {
            TextDrawDestroy(g_MKIT_TD[i]);
            g_MKIT_TD[i] = Text:INVALID_TEXT_DRAW;
        }
    }
    return 1;
}

stock MKIT_Show(playerid)
{
    if (g_MKIT_Open[playerid]) return 0;
    TDUI_SetActive(playerid, g_MKIT_ScreenId);
    g_MKIT_Open[playerid] = true;
    for (new i = 0; i < E_MKIT_GTD_COUNT; i++) TextDrawShowForPlayer(playerid, g_MKIT_TD[i]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL] = CreatePlayerTextDraw(playerid, 193.78, 143.32, "\x96;a\xAF;a\x9E;\xA8;\x99;a");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 0.210, 0.960);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 250.00, 18.68);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 1);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL] = CreatePlayerTextDraw(playerid, 194.68, 189.60, "\x8C;\x9E;a\xA0;\x9C;\xAE;\x9A;\xA8;");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 0.210, 0.960);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 250.00, 19.40);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 0xE7E5E4FF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 1);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL] = CreatePlayerTextDraw(playerid, 197.35, 236.32, "\x96;\x9C;\xA6;\x9C;\xA6;e\x9C;");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 0.210, 0.960);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 250.00, 18.68);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 0xE7E5E4FF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 1);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL] = CreatePlayerTextDraw(playerid, 196.62, 281.60, "Cap\xAF;a\x9E;e");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 0.210, 0.960);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 250.00, 19.40);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 0xE7E5E4FF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 1);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD] = CreatePlayerTextDraw(playerid, 376.00, 129.00, "_");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 5);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 0.250, 1.000);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 84.00, 104.53);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 0);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 0x00000000);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], _TD_BOOL(1));
    PlayerTextDrawSetPreviewModel(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], 2880);
    PlayerTextDrawSetPreviewRot(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], -45.00, 0.00, -30.00, 1.00);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM] = CreatePlayerTextDraw(playerid, 334.00, 236.00, "\x96;a\xAF;a\x9E;\xA8;\x99;a");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 0.270, 1.180);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 620.00, 0.00);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 0xF8FAFCFF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 0);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], 0x000000CC);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1] = CreatePlayerTextDraw(playerid, 334.00, 254.00, "\x8F;pa\x9A;\x9C;\xA0;\x9C;o\xAE;\xAE;oe \xAF;o\x9E;\x9A;a\xA2;ckoe \x97;\x9E;\xAB;\x9A;o");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 0.160, 0.740);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 620.00, 0.00);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 0xA8A29EFF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 0);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], 0x000000CC);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2] = CreatePlayerTextDraw(playerid, 334.00, 265.00, "\x9C;\x9F; kykypy\x9F;\xAE;o\x9D; \xAF;yk\x9C;.");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 0.160, 0.740);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 620.00, 0.00);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 0xA8A29EFF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 0);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], 0x000000CC);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP] = CreatePlayerTextDraw(playerid, 502.00, 292.00, "+15 HP");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 2);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 0.190, 0.940);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 0.00, 0.00);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 3);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 0x4ADE80FF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 0);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], 0x000000CC);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL] = CreatePlayerTextDraw(playerid, 290.25, 340.77, "\x8B;\xA8;\x97;pa\xA6;\xA9;");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 0.210, 0.940);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 356.00, 16.23);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 1);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL]);
    g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL] = CreatePlayerTextDraw(playerid, 398.62, 341.50, "\x88;akp\xA8;\xA6;\xA9; x");
    PlayerTextDrawFont(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 0.170, 0.800);
    PlayerTextDrawTextSize(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 444.00, 14.50);
    PlayerTextDrawAlignment(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 1);
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 0xD6D3D1FF);
    PlayerTextDrawSetOutline(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 1);
    PlayerTextDrawSetShadow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL]);
    SelectTextDraw(playerid, 0xF5A623FF);
    return 1;
}

forward MKIT_Hide(playerid);
public MKIT_Hide(playerid)
{
    if (!g_MKIT_Open[playerid]) return 0;
    g_MKIT_Open[playerid] = false;
    for (new i = 0; i < E_MKIT_GTD_COUNT; i++) TextDrawHideForPlayer(playerid, g_MKIT_TD[i]);
    for (new i = 0; i < E_MKIT_PTD_COUNT; i++) {
        if (g_MKIT_PTD[playerid][i] != PlayerText:INVALID_TEXT_DRAW) {
            PlayerTextDrawDestroy(playerid, g_MKIT_PTD[playerid][i]);
            g_MKIT_PTD[playerid][i] = PlayerText:INVALID_TEXT_DRAW;
        }
    }
    CancelSelectTextDraw(playerid);
    TDUI_ClearActive(playerid, g_MKIT_ScreenId);
    return 1;
}

stock MKIT_SetText_btn_d1(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], text);
    return 1;
}

stock MKIT_SetColor_btn_d1(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL]);
    return 1;
}

stock MKIT_SetText_btn_d2(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], text);
    return 1;
}

stock MKIT_SetColor_btn_d2(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL]);
    return 1;
}

stock MKIT_SetText_btn_d3(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], text);
    return 1;
}

stock MKIT_SetColor_btn_d3(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL]);
    return 1;
}

stock MKIT_SetText_btn_d4(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], text);
    return 1;
}

stock MKIT_SetColor_btn_d4(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL]);
    return 1;
}

stock MKIT_SetModel_det_mod(playerid, modelid, Float:rx = -45.00, Float:ry = 0.00, Float:rz = -30.00, Float:zoom = 1.00)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetPreviewModel(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], modelid);
    PlayerTextDrawSetPreviewRot(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], rx, ry, rz, zoom);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD]);
    return 1;
}

stock MKIT_SetModelRot_det_mod(playerid, Float:rx, Float:ry, Float:rz, Float:zoom = 1.00)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetPreviewRot(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], rx, ry, rz, zoom);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD]);
    return 1;
}

stock MKIT_SetColor_det_mod(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD]);
    return 1;
}

stock MKIT_SetText_det_nm(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM], text);
    return 1;
}

stock MKIT_SetText_det_d1(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1], text);
    return 1;
}

stock MKIT_SetText_det_d2(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2], text);
    return 1;
}

stock MKIT_SetText_det_hp(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP], text);
    return 1;
}

stock MKIT_SetText_btn_sel(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], text);
    return 1;
}

stock MKIT_SetColor_btn_sel(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL]);
    return 1;
}

stock MKIT_SetText_btn_cls(playerid, const text[])
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], text);
    return 1;
}

stock MKIT_SetColor_btn_cls(playerid, color)
{
    if (!g_MKIT_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL], color);
    PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL]);
    return 1;
}

stock MKIT_SetVisible_btn_d1(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL]);
    }
    return 1;
}

stock MKIT_SetVisible_btn_d2(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL]);
    }
    return 1;
}

stock MKIT_SetVisible_btn_d3(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL]);
    }
    return 1;
}

stock MKIT_SetVisible_btn_d4(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL]);
    }
    return 1;
}

stock MKIT_SetVisible_det_mod(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_MOD]);
    }
    return 1;
}

stock MKIT_SetVisible_det_nm(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_NM]);
    }
    return 1;
}

stock MKIT_SetVisible_det_d1(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D1]);
    }
    return 1;
}

stock MKIT_SetVisible_det_d2(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_D2]);
    }
    return 1;
}

stock MKIT_SetVisible_det_hp(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_DET_HP]);
    }
    return 1;
}

stock MKIT_SetVisible_btn_sel(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL]);
    }
    return 1;
}

stock MKIT_SetVisible_btn_cls(playerid, bool:visible)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL]);
    }
    return 1;
}

stock MKIT_OnClickTD(playerid, Text:clickedid)
{
    #pragma unused clickedid
    if (!g_MKIT_Open[playerid]) return 0;
    return 0;
}

stock MKIT_OnClickPlayerTD(playerid, PlayerText:playertextid)
{
    if (!g_MKIT_Open[playerid]) return 0;
    if (playertextid == g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D1_LBL]) { CallLocalFunction("MKIT_On_dish_1", "i", playerid); return 1; }
    if (playertextid == g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D2_LBL]) { CallLocalFunction("MKIT_On_dish_2", "i", playerid); return 1; }
    if (playertextid == g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D3_LBL]) { CallLocalFunction("MKIT_On_dish_3", "i", playerid); return 1; }
    if (playertextid == g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_D4_LBL]) { CallLocalFunction("MKIT_On_dish_4", "i", playerid); return 1; }
    if (playertextid == g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_SEL_LBL]) { CallLocalFunction("MKIT_On_select", "i", playerid); return 1; }
    if (playertextid == g_MKIT_PTD[playerid][P_MKIT_TD_MKIT_BTN_CLS_LBL]) { CallLocalFunction("MKIT_On_close", "i", playerid); return 1; }
    return 0;
}
