// =============================================================================
// Auto-generated SA:MP 0.3.7-R5 / open.mp HUD: HMS
// Global TDs: 2 | Player TDs: 0 | Font4/5 Slots: 0/200
// DO NOT EDIT BY HAND — regenerate via `python scripts/td.py build`
// =============================================================================

#if defined _INC_HMS_GEN
    #endinput
#endif
#define _INC_HMS_GEN

#include <a_samp>

#if !defined _TD_BOOL
    #if defined _INC_open_mp
        #define _TD_BOOL(%0) (bool:(%0))
    #else
        #define _TD_BOOL(%0) (%0)
    #endif
#endif

#define G_HMS_TD_HMS_HMS_TITLE (0)
#define G_HMS_TD_HMS_HMS_VER (1)
#define E_HMS_GTD_COUNT (2)
static Text:g_HMS_TD[E_HMS_GTD_COUNT] = {Text:INVALID_TEXT_DRAW, ...};

static bool:g_HMS_Open[MAX_PLAYERS];

stock HMS_InitGlobal()
{
    g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE] = TextDrawCreate(544.00, 8.00, "HackMySoftware");
    TextDrawFont(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 2);
    TextDrawLetterSize(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 0.360, 1.650);
    TextDrawTextSize(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 0.00, 300.00);
    TextDrawAlignment(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 2);
    TextDrawColor(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 0x00E824FF);
    TextDrawSetOutline(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 1);
    TextDrawSetShadow(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 0);
    TextDrawBackgroundColor(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], 0x000000FF);
    TextDrawSetProportional(g_HMS_TD[G_HMS_TD_HMS_HMS_TITLE], _TD_BOOL(1));
    g_HMS_TD[G_HMS_TD_HMS_HMS_VER] = TextDrawCreate(566.00, 25.00, "version: 4.1");
    TextDrawFont(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 1);
    TextDrawLetterSize(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 0.280, 1.220);
    TextDrawTextSize(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 0.00, 300.00);
    TextDrawAlignment(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 2);
    TextDrawColor(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 0xF8FAFCFF);
    TextDrawSetOutline(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 1);
    TextDrawSetShadow(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 0);
    TextDrawBackgroundColor(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], 0x000000FF);
    TextDrawSetProportional(g_HMS_TD[G_HMS_TD_HMS_HMS_VER], _TD_BOOL(1));
    return 1;
}

stock HMS_ExitGlobal()
{
    for (new i = 0; i < E_HMS_GTD_COUNT; i++) {
        if (g_HMS_TD[i] != Text:INVALID_TEXT_DRAW) {
            TextDrawDestroy(g_HMS_TD[i]);
            g_HMS_TD[i] = Text:INVALID_TEXT_DRAW;
        }
    }
    return 1;
}

stock HMS_Show(playerid)
{
    if (g_HMS_Open[playerid]) return 0;
    g_HMS_Open[playerid] = true;
    for (new i = 0; i < E_HMS_GTD_COUNT; i++) TextDrawShowForPlayer(playerid, g_HMS_TD[i]);
    return 1;
}

forward HMS_Hide(playerid);
public HMS_Hide(playerid)
{
    if (!g_HMS_Open[playerid]) return 0;
    g_HMS_Open[playerid] = false;
    for (new i = 0; i < E_HMS_GTD_COUNT; i++) TextDrawHideForPlayer(playerid, g_HMS_TD[i]);
    return 1;
}
