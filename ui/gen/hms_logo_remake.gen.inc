// =============================================================================
// Auto-generated SA:MP 0.3.7-R5 / open.mp HUD: HMSR
// Global TDs: 16 | Player TDs: 0 | Font4/5 Slots: 12/200
// DO NOT EDIT BY HAND — regenerate via `python scripts/td.py build`
// =============================================================================

#if defined _INC_HMSR_GEN
    #endinput
#endif
#define _INC_HMSR_GEN

#include <a_samp>

#if !defined _TD_BOOL
    #if defined _INC_open_mp
        #define _TD_BOOL(%0) (bool:(%0))
    #else
        #define _TD_BOOL(%0) (%0)
    #endif
#endif

#define G_HMSR_TD_HMSR_BG (0)
#define G_HMSR_TD_HMSR_L_BAR (1)
#define G_HMSR_TD_HMSR_TOP_LN (2)
#define G_HMSR_TD_HMSR_BOT_LN (3)
#define G_HMSR_TD_HMSR_RT_C1 (4)
#define G_HMSR_TD_HMSR_RT_C2 (5)
#define G_HMSR_TD_HMSR_RB_C1 (6)
#define G_HMSR_TD_HMSR_RB_C2 (7)
#define G_HMSR_TD_HMSR_BRAND_1 (8)
#define G_HMSR_TD_HMSR_BRAND_2 (9)
#define G_HMSR_TD_HMSR_VER_BDG_L (10)
#define G_HMSR_TD_HMSR_VER_BDG_R (11)
#define G_HMSR_TD_HMSR_VER_BDG_M (12)
#define G_HMSR_TD_HMSR_VER_BDG_LBL (13)
#define G_HMSR_TD_HMSR_ST_DOT (14)
#define G_HMSR_TD_HMSR_SUB_TX (15)
#define E_HMSR_GTD_COUNT (16)
static Text:g_HMSR_TD[E_HMSR_GTD_COUNT] = {Text:INVALID_TEXT_DRAW, ...};

static bool:g_HMSR_Open[MAX_PLAYERS];

stock HMSR_InitGlobal()
{
    g_HMSR_TD[G_HMSR_TD_HMSR_BG] = TextDrawCreate(476.00, 10.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 152.00, 40.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 0x0A0F14E8);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_BG], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_BG], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR] = TextDrawCreate(476.00, 10.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 2.40, 40.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_L_BAR], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN] = TextDrawCreate(478.00, 10.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 150.00, 1.20);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 0x00FF5566);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_TOP_LN], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN] = TextDrawCreate(478.00, 48.80, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 150.00, 1.20);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 0x00FF5544);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_BOT_LN], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1] = TextDrawCreate(616.00, 10.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 12.00, 1.60);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C1], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2] = TextDrawCreate(626.40, 10.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 1.60, 10.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_RT_C2], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1] = TextDrawCreate(616.00, 48.40, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 12.00, 1.60);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C1], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2] = TextDrawCreate(626.40, 40.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 1.60, 10.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], 0x00000000);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_RB_C2], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1] = TextDrawCreate(484.00, 14.00, "~>~ ~w~HACKMY");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 2);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 0.210, 1.020);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 620.00, 0.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 1);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], 0x000000FF);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_1], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2] = TextDrawCreate(530.00, 14.00, "SOFTWARE");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 2);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 0.210, 1.020);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 620.00, 0.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 1);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], 0x000000FF);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_BRAND_2], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L] = TextDrawCreate(481.45, 28.83, "LD_BEAT:chit");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 15.55, 19.35);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 0x00D84AFF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], 0x000000FF);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_L], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R] = TextDrawCreate(503.00, 28.83, "LD_BEAT:chit");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 15.55, 19.35);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 0x00D84AFF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], 0x000000FF);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_R], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M] = TextDrawCreate(488.97, 32.00, "LD_SPAC:white");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 22.05, 13.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 0x00D84AFF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], 0x000000FF);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_M], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL] = TextDrawCreate(500.25, 34.97, "v4.1");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 2);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 0.140, 0.680);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 0.00, 28.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 2);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 0x07140BFF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], 0x00000088);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_VER_BDG_LBL], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT] = TextDrawCreate(521.00, 35.00, "LD_BEAT:chit");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 4);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 0.250, 1.000);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 6.00, 7.47);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 0x00FF55FF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], 0x000000FF);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_ST_DOT], _TD_BOOL(1));
    g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX] = TextDrawCreate(530.00, 34.50, "CHEAT SANDBOX");
    TextDrawFont(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 1);
    TextDrawLetterSize(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 0.160, 0.720);
    TextDrawTextSize(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 620.00, 0.00);
    TextDrawAlignment(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 1);
    TextDrawColor(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 0x86EFACFF);
    TextDrawSetOutline(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 0);
    TextDrawSetShadow(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 0);
    TextDrawBackgroundColor(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], 0x000000CC);
    TextDrawSetProportional(g_HMSR_TD[G_HMSR_TD_HMSR_SUB_TX], _TD_BOOL(1));
    return 1;
}

stock HMSR_ExitGlobal()
{
    for (new i = 0; i < E_HMSR_GTD_COUNT; i++) {
        if (g_HMSR_TD[i] != Text:INVALID_TEXT_DRAW) {
            TextDrawDestroy(g_HMSR_TD[i]);
            g_HMSR_TD[i] = Text:INVALID_TEXT_DRAW;
        }
    }
    return 1;
}

stock HMSR_Show(playerid)
{
    if (g_HMSR_Open[playerid]) return 0;
    g_HMSR_Open[playerid] = true;
    for (new i = 0; i < E_HMSR_GTD_COUNT; i++) TextDrawShowForPlayer(playerid, g_HMSR_TD[i]);
    return 1;
}

forward HMSR_Hide(playerid);
public HMSR_Hide(playerid)
{
    if (!g_HMSR_Open[playerid]) return 0;
    g_HMSR_Open[playerid] = false;
    for (new i = 0; i < E_HMSR_GTD_COUNT; i++) TextDrawHideForPlayer(playerid, g_HMSR_TD[i]);
    return 1;
}
