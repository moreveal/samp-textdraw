// =============================================================================
// td_ui.inc — Shared runtime for samp-textdraw generated screens
// Handles: active screen registry, ESC cancel, OnPlayerDisconnect cleanup,
//          30 FPS easing helper, and safe UseBox bar updates.
// =============================================================================
#if defined _INC_TD_UI
    #endinput
#endif
#define _INC_TD_UI

#include <a_samp>

#if !defined TDUI_MAX_SCREENS
    #define TDUI_MAX_SCREENS (32)
#endif
#if !defined TDUI_INVALID_SCREEN
    #define TDUI_INVALID_SCREEN (-1)
#endif

static g_TDUI_ActiveScreen[MAX_PLAYERS] = {-1, ...};
static g_TDUI_HideCallback[TDUI_MAX_SCREENS][32];
static g_TDUI_ScreenCount = 0;

stock TDUI_RegisterScreen(const hideCallback[])
{
    if (g_TDUI_ScreenCount >= TDUI_MAX_SCREENS) return -1;
    new id = g_TDUI_ScreenCount++;
    strmid(g_TDUI_HideCallback[id], hideCallback, 0, strlen(hideCallback), 32);
    return id;
}

stock TDUI_SetActive(playerid, screenId)
{
    if (g_TDUI_ActiveScreen[playerid] != -1 && g_TDUI_ActiveScreen[playerid] != screenId)
    {
        TDUI_CloseActive(playerid);
    }
    g_TDUI_ActiveScreen[playerid] = screenId;
    return 1;
}

stock TDUI_ClearActive(playerid, screenId)
{
    if (g_TDUI_ActiveScreen[playerid] == screenId)
    {
        g_TDUI_ActiveScreen[playerid] = -1;
    }
    return 1;
}

stock TDUI_CloseActive(playerid)
{
    new sid = g_TDUI_ActiveScreen[playerid];
    if (sid >= 0 && sid < g_TDUI_ScreenCount && g_TDUI_HideCallback[sid][0] != EOS)
    {
        g_TDUI_ActiveScreen[playerid] = -1;
        CallLocalFunction(g_TDUI_HideCallback[sid], "d", playerid);
        return 1;
    }
    return 0;
}

stock Float:TDUI_EaseOutCubic(Float:t)
{
    if (t < 0.0) t = 0.0;
    else if (t > 1.0) t = 1.0;
    new Float:inv = 1.0 - t;
    return 1.0 - (inv * inv * inv);
}

stock TDUI_OnPlayerDisconnect(playerid)
{
    return TDUI_CloseActive(playerid);
}

stock TDUI_OnClickTextDraw(playerid, Text:clickedid)
{
    if (clickedid == Text:INVALID_TEXT_DRAW && g_TDUI_ActiveScreen[playerid] != -1)
    {
        return TDUI_CloseActive(playerid);
    }
    return 0;
}
