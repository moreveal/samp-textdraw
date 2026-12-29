// =============================================================================
// Auto-generated SA:MP 0.3.7-R5 / open.mp UI: C5050
// Global TDs: 37 | Player TDs: 5 | Font4/5 Slots: 24/200
// DO NOT EDIT BY HAND — regenerate via `python scripts/td.py build`
// =============================================================================

#if defined _INC_C5050_GEN
    #endinput
#endif
#define _INC_C5050_GEN

#include "td_ui.inc"

#if !defined _TD_BOOL
    #if defined _INC_open_mp
        #define _TD_BOOL(%0) (bool:(%0))
    #else
        #define _TD_BOOL(%0) (%0)
    #endif
#endif

#define G_C5050_TD_C5050_SHEET_TL (0)
#define G_C5050_TD_C5050_SHEET_TR (1)
#define G_C5050_TD_C5050_SHEET_BL (2)
#define G_C5050_TD_C5050_SHEET_BR (3)
#define G_C5050_TD_C5050_SHEET_H (4)
#define G_C5050_TD_C5050_SHEET_V (5)
#define G_C5050_TD_C5050_CLS_BG (6)
#define G_C5050_TD_C5050_HERO_1 (7)
#define G_C5050_TD_C5050_HERO_2 (8)
#define G_C5050_TD_C5050_HERO_3 (9)
#define G_C5050_TD_C5050_APP_BG (10)
#define G_C5050_TD_C5050_APP_TX (11)
#define G_C5050_TD_C5050_SUB_H (12)
#define G_C5050_TD_C5050_DESC_1 (13)
#define G_C5050_TD_C5050_DESC_2 (14)
#define G_C5050_TD_C5050_DESC_3 (15)
#define G_C5050_TD_C5050_DESC_4 (16)
#define G_C5050_TD_C5050_SEC_1 (17)
#define G_C5050_TD_C5050_R1_MOD (18)
#define G_C5050_TD_C5050_R1_T1 (19)
#define G_C5050_TD_C5050_R1_T2 (20)
#define G_C5050_TD_C5050_R1_RO (21)
#define G_C5050_TD_C5050_SEP_1 (22)
#define G_C5050_TD_C5050_R2_MOD (23)
#define G_C5050_TD_C5050_R2_T1 (24)
#define G_C5050_TD_C5050_R2_RO (25)
#define G_C5050_TD_C5050_SEC_2 (26)
#define G_C5050_TD_C5050_R3_MOD (27)
#define G_C5050_TD_C5050_R3_T1 (28)
#define G_C5050_TD_C5050_R3_T2 (29)
#define G_C5050_TD_C5050_R3_RO (30)
#define G_C5050_TD_C5050_CART_BG_TL (31)
#define G_C5050_TD_C5050_CART_BG_TR (32)
#define G_C5050_TD_C5050_CART_BG_BL (33)
#define G_C5050_TD_C5050_CART_BG_BR (34)
#define G_C5050_TD_C5050_CART_BG_H (35)
#define G_C5050_TD_C5050_CART_BG_V (36)
#define E_C5050_GTD_COUNT (37)
static Text:g_C5050_TD[E_C5050_GTD_COUNT] = {Text:INVALID_TEXT_DRAW, ...};

#define P_C5050_TD_C5050_BTN_CLS_LBL (0)
#define P_C5050_TD_C5050_R1_RI (1)
#define P_C5050_TD_C5050_R2_RI (2)
#define P_C5050_TD_C5050_R3_RI (3)
#define P_C5050_TD_C5050_BTN_CART_LBL (4)
#define E_C5050_PTD_COUNT (5)
static PlayerText:g_C5050_PTD[MAX_PLAYERS][E_C5050_PTD_COUNT];

static bool:g_C5050_Open[MAX_PLAYERS];
static g_C5050_ScreenId = TDUI_INVALID_SCREEN;

stock C5050_InitGlobal()
{
    g_C5050_ScreenId = TDUI_RegisterScreen("C5050_Hide");
    g_C5050_TD[G_C5050_TD_C5050_SHEET_TL] = TextDrawCreate(218.09, 9.14, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 23.81, 29.64);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SHEET_TL], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SHEET_TR] = TextDrawCreate(398.09, 9.14, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 23.81, 29.64);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SHEET_TR], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SHEET_BL] = TextDrawCreate(218.09, 409.23, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 23.81, 29.64);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SHEET_BL], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SHEET_BR] = TextDrawCreate(398.09, 409.23, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 23.81, 29.64);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SHEET_BR], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SHEET_H] = TextDrawCreate(222.00, 23.71, "LD_SPAC:white");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 196.00, 400.59);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SHEET_H], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SHEET_V] = TextDrawCreate(229.75, 14.00, "LD_SPAC:white");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 180.50, 420.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SHEET_V], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CLS_BG] = TextDrawCreate(392.00, 22.00, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 17.00, 21.16);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 0xE5E7EBFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], 0x000000FF);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CLS_BG], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_HERO_1] = TextDrawCreate(320.00, 24.00, "KY\x8C;O\xAD;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 3);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 0.440, 2.150);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 0.00, 300.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 2);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 0x111111FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_HERO_1], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_HERO_1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_HERO_2] = TextDrawCreate(320.00, 46.00, "5050");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 3);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 0.620, 2.950);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 0.00, 300.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 2);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 0x111111FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_HERO_2], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_HERO_2], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_HERO_3] = TextDrawCreate(320.00, 79.00, "2 \x8C;O \x89;E\xAD;E 1");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 2);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 0.240, 1.120);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 0.00, 300.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 2);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 0x111111FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_HERO_3], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_HERO_3], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_APP_BG] = TextDrawCreate(270.00, 96.00, "LD_SPAC:white");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 100.00, 11.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_APP_BG], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_APP_BG], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_APP_TX] = TextDrawCreate(294.03, 98.28, "\x8F;O\x87;\x92;KO \x8B; \x8C;P\x85;\x87;O\x84;E\xAD;\x85;\x85;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 0.140, 0.660);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_APP_TX], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_APP_TX], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SUB_H] = TextDrawCreate(234.00, 120.00, "KY\x8C;O\xAD; 5050");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 2);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 0.230, 1.080);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 0x111111FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SUB_H], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SUB_H], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_DESC_1] = TextDrawCreate(234.00, 138.00, "Yc\xA3;e\x9D; \xA2;oc\xA3;o\x9E;\xA9;\x9F;o\xA2;a\xA6;\xA9;c\xAC; ko\x9A;o\xAF;! \x8F;o\x9E;\xA9;ko ce\x99;o\x9A;\xAE;\xAC;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 0.150, 0.720);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 0x374151FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_DESC_1], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_DESC_1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_DESC_2] = TextDrawCreate(234.00, 148.00, "2 \xA3;o \xA0;e\xAE;e 1.");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 0.150, 0.720);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 0x374151FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_DESC_2], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_DESC_2], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_DESC_3] = TextDrawCreate(234.00, 158.00, "~]~ \x8B; \xAE;eko\xA6;op\xA8;x pec\xA6;opa\xAE;ax \xA3;po\x9A;yk\xA6;\xA8; \x9C; \xA0;e\xAE;\xA8;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 0.150, 0.720);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 0x4B5563FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_DESC_3], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_DESC_3], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_DESC_4] = TextDrawCreate(234.00, 168.00, "\xAF;o\x99;y\xA6; o\xA6;\x9E;\x9C;\xA4;a\xA6;\xA9;c\xAC;.");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 0.150, 0.720);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 0x4B5563FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_DESC_4], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_DESC_4], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SEC_1] = TextDrawCreate(234.00, 188.00, "\x80;\x9E;\xAB;\x9A;o 1");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 2);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 0.170, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 0x111111FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SEC_1], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SEC_1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R1_MOD] = TextDrawCreate(230.00, 204.00, "_");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 5);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 36.00, 44.80);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], 2769);
    TextDrawSetPreviewRot(g_C5050_TD[G_C5050_TD_C5050_R1_MOD], -25.00, 0.00, -135.00, 0.85);
    g_C5050_TD[G_C5050_TD_C5050_R1_T1] = TextDrawCreate(270.00, 218.00, "\x8E;e\x98;po\x9E;\x9E; \x83;e \x87;\xAB;kc");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 0.190, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 0x111827FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R1_T1], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R1_T1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R1_T2] = TextDrawCreate(270.00, 230.00, "op\x9C;\x99;\x9C;\xAE;a\x9E;\xA9;\xAE;\xA8;\x9D;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 0.190, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 0x111827FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R1_T2], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R1_T2], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R1_RO] = TextDrawCreate(392.00, 219.00, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 15.00, 18.67);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 0x9CA3AFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R1_RO], 0x000000FF);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R1_RO], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SEP_1] = TextDrawCreate(234.00, 252.00, "LD_SPAC:white");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 172.00, 1.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 0xF3F4F6FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SEP_1], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SEP_1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R2_MOD] = TextDrawCreate(230.00, 254.00, "_");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 5);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 36.00, 44.80);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 0xFFE0CCFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], 2769);
    TextDrawSetPreviewRot(g_C5050_TD[G_C5050_TD_C5050_R2_MOD], -20.00, 10.00, -145.00, 0.85);
    g_C5050_TD[G_C5050_TD_C5050_R2_T1] = TextDrawCreate(270.00, 270.00, "\x8E;e\x98;po\x9E;\x9E; \x83;e \x87;\xAB;kc oc\xA6;p\xA8;\x9D;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 0.190, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 0x111827FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R2_T1], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R2_T1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R2_RO] = TextDrawCreate(392.00, 267.00, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 15.00, 18.67);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 0x9CA3AFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R2_RO], 0x000000FF);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R2_RO], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_SEC_2] = TextDrawCreate(234.00, 308.00, "\x80;\x9E;\xAB;\x9A;o 2");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 2);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 0.170, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 0x111111FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_SEC_2], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_SEC_2], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R3_MOD] = TextDrawCreate(230.00, 322.00, "_");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 5);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 36.00, 44.80);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 0xFFFFFFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], _TD_BOOL(1));
    TextDrawSetPreviewModel(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], 2769);
    TextDrawSetPreviewRot(g_C5050_TD[G_C5050_TD_C5050_R3_MOD], -25.00, 0.00, -135.00, 0.85);
    g_C5050_TD[G_C5050_TD_C5050_R3_T1] = TextDrawCreate(270.00, 336.00, "\x8E;e\x98;po\x9E;\x9E; \x83;e \x87;\xAB;kc");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 0.190, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 0x111827FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R3_T1], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R3_T1], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R3_T2] = TextDrawCreate(270.00, 348.00, "op\x9C;\x99;\x9C;\xAE;a\x9E;\xA9;\xAE;\xA8;\x9D;");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 1);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 0.190, 0.860);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 620.00, 0.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 0x111827FF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R3_T2], 0x000000CC);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R3_T2], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_R3_RO] = TextDrawCreate(392.00, 337.00, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 15.00, 18.67);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 0x9CA3AFFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_R3_RO], 0x000000FF);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_R3_RO], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL] = TextDrawCreate(231.56, 390.96, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 14.88, 18.52);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TL], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR] = TextDrawCreate(393.56, 390.96, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 14.88, 18.52);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CART_BG_TR], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL] = TextDrawCreate(231.56, 406.52, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 14.88, 18.52);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BL], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR] = TextDrawCreate(393.56, 406.52, "LD_BEAT:chit");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 14.88, 18.52);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CART_BG_BR], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CART_BG_H] = TextDrawCreate(234.00, 399.97, "LD_SPAC:white");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 172.00, 16.06);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CART_BG_H], _TD_BOOL(1));
    g_C5050_TD[G_C5050_TD_C5050_CART_BG_V] = TextDrawCreate(238.75, 394.00, "LD_SPAC:white");
    TextDrawFont(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 4);
    TextDrawLetterSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 0.250, 1.000);
    TextDrawTextSize(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 162.50, 28.00);
    TextDrawAlignment(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 1);
    TextDrawColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 0xE4002BFF);
    TextDrawSetOutline(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 0);
    TextDrawSetShadow(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 0);
    TextDrawBackgroundColor(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], 0x00000000);
    TextDrawSetProportional(g_C5050_TD[G_C5050_TD_C5050_CART_BG_V], _TD_BOOL(1));
    return 1;
}

stock C5050_ExitGlobal()
{
    for (new i = 0; i < E_C5050_GTD_COUNT; i++) {
        if (g_C5050_TD[i] != Text:INVALID_TEXT_DRAW) {
            TextDrawDestroy(g_C5050_TD[i]);
            g_C5050_TD[i] = Text:INVALID_TEXT_DRAW;
        }
    }
    return 1;
}

stock C5050_Show(playerid)
{
    if (g_C5050_Open[playerid]) return 0;
    TDUI_SetActive(playerid, g_C5050_ScreenId);
    g_C5050_Open[playerid] = true;
    for (new i = 0; i < E_C5050_GTD_COUNT; i++) TextDrawShowForPlayer(playerid, g_C5050_TD[i]);
    g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL] = CreatePlayerTextDraw(playerid, 398.90, 28.99, "X");
    PlayerTextDrawFont(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 0.160, 0.720);
    PlayerTextDrawTextSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 409.00, 12.01);
    PlayerTextDrawAlignment(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 1);
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 0x4B5563FF);
    PlayerTextDrawSetOutline(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 0);
    PlayerTextDrawSetShadow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL]);
    g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI] = CreatePlayerTextDraw(playerid, 394.00, 221.50, "LD_BEAT:chit");
    PlayerTextDrawFont(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 4);
    PlayerTextDrawLetterSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 0.250, 1.000);
    PlayerTextDrawTextSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 11.00, 13.69);
    PlayerTextDrawAlignment(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 1);
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 0);
    PlayerTextDrawSetShadow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 0);
    PlayerTextDrawBackgroundColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], 0x000000FF);
    PlayerTextDrawSetProportional(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI]);
    g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI] = CreatePlayerTextDraw(playerid, 394.00, 269.50, "LD_BEAT:chit");
    PlayerTextDrawFont(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 4);
    PlayerTextDrawLetterSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 0.250, 1.000);
    PlayerTextDrawTextSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 11.00, 13.69);
    PlayerTextDrawAlignment(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 1);
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 0);
    PlayerTextDrawSetShadow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 0);
    PlayerTextDrawBackgroundColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], 0x000000FF);
    PlayerTextDrawSetProportional(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI]);
    g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI] = CreatePlayerTextDraw(playerid, 394.00, 339.50, "LD_BEAT:chit");
    PlayerTextDrawFont(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 4);
    PlayerTextDrawLetterSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 0.250, 1.000);
    PlayerTextDrawTextSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 11.00, 13.69);
    PlayerTextDrawAlignment(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 1);
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 0);
    PlayerTextDrawSetShadow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 0);
    PlayerTextDrawBackgroundColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], 0x000000FF);
    PlayerTextDrawSetProportional(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI]);
    g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL] = CreatePlayerTextDraw(playerid, 294.70, 402.60, "\x8B; kop\x9F;\x9C;\xAE;y 124 P");
    PlayerTextDrawFont(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 1);
    PlayerTextDrawLetterSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 0.210, 0.960);
    PlayerTextDrawTextSize(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 404.00, 18.40);
    PlayerTextDrawAlignment(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 1);
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 0xFFFFFFFF);
    PlayerTextDrawSetOutline(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 0);
    PlayerTextDrawSetShadow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 0);
    PlayerTextDrawBackgroundColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], 0x000000AA);
    PlayerTextDrawSetProportional(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], _TD_BOOL(1));
    PlayerTextDrawSetSelectable(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], _TD_BOOL(1));
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL]);
    SelectTextDraw(playerid, 0x111827FF);
    return 1;
}

forward C5050_Hide(playerid);
public C5050_Hide(playerid)
{
    if (!g_C5050_Open[playerid]) return 0;
    g_C5050_Open[playerid] = false;
    for (new i = 0; i < E_C5050_GTD_COUNT; i++) TextDrawHideForPlayer(playerid, g_C5050_TD[i]);
    for (new i = 0; i < E_C5050_PTD_COUNT; i++) {
        if (g_C5050_PTD[playerid][i] != PlayerText:INVALID_TEXT_DRAW) {
            PlayerTextDrawDestroy(playerid, g_C5050_PTD[playerid][i]);
            g_C5050_PTD[playerid][i] = PlayerText:INVALID_TEXT_DRAW;
        }
    }
    CancelSelectTextDraw(playerid);
    TDUI_ClearActive(playerid, g_C5050_ScreenId);
    return 1;
}

stock C5050_SetText_btn_cls(playerid, const text[])
{
    if (!g_C5050_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], text);
    return 1;
}

stock C5050_SetColor_btn_cls(playerid, color)
{
    if (!g_C5050_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL], color);
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL]);
    return 1;
}

stock C5050_SetText_btn_cart(playerid, const text[])
{
    if (!g_C5050_Open[playerid]) return 0;
    PlayerTextDrawSetString(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], text);
    return 1;
}

stock C5050_SetColor_btn_cart(playerid, color)
{
    if (!g_C5050_Open[playerid]) return 0;
    PlayerTextDrawColor(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL], color);
    PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL]);
    return 1;
}

stock C5050_SetVisible_btn_cls(playerid, bool:visible)
{
    if (!g_C5050_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL]);
    }
    return 1;
}

stock C5050_SetVisible_r1_ri(playerid, bool:visible)
{
    if (!g_C5050_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI]);
    } else {
        PlayerTextDrawHide(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI]);
    }
    return 1;
}

stock C5050_SetVisible_r2_ri(playerid, bool:visible)
{
    if (!g_C5050_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI]);
    } else {
        PlayerTextDrawHide(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI]);
    }
    return 1;
}

stock C5050_SetVisible_r3_ri(playerid, bool:visible)
{
    if (!g_C5050_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI]);
    } else {
        PlayerTextDrawHide(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI]);
    }
    return 1;
}

stock C5050_SetVisible_btn_cart(playerid, bool:visible)
{
    if (!g_C5050_Open[playerid]) return 0;
    if (visible) {
        PlayerTextDrawShow(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL]);
    } else {
        PlayerTextDrawHide(playerid, g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL]);
    }
    return 1;
}

stock C5050_OnClickTD(playerid, Text:clickedid)
{
    #pragma unused clickedid
    if (!g_C5050_Open[playerid]) return 0;
    return 0;
}

stock C5050_OnClickPlayerTD(playerid, PlayerText:playertextid)
{
    if (!g_C5050_Open[playerid]) return 0;
    if (playertextid == g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CLS_LBL]) { CallLocalFunction("C5050_On_close", "i", playerid); return 1; }
    if (playertextid == g_C5050_PTD[playerid][P_C5050_TD_C5050_R1_RI]) { CallLocalFunction("C5050_On_pick_1a", "i", playerid); return 1; }
    if (playertextid == g_C5050_PTD[playerid][P_C5050_TD_C5050_R2_RI]) { CallLocalFunction("C5050_On_pick_1b", "i", playerid); return 1; }
    if (playertextid == g_C5050_PTD[playerid][P_C5050_TD_C5050_R3_RI]) { CallLocalFunction("C5050_On_pick_2a", "i", playerid); return 1; }
    if (playertextid == g_C5050_PTD[playerid][P_C5050_TD_C5050_BTN_CART_LBL]) { CallLocalFunction("C5050_On_add_cart", "i", playerid); return 1; }
    return 0;
}
