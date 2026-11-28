#!/bin/sh
# Power menu via fuzzel. Bound to Alt+Shift+d in the sway config.
choice=$(printf '%s\n' lock logout suspend reboot shutdown \
    | fuzzel --dmenu --prompt 'power > ' --lines 5 --width 20)

case "$choice" in
    lock)     pidof hyprlock || hyprlock ;;
    logout)   swaymsg exit ;;
    suspend)  systemctl suspend ;;
    reboot)   systemctl reboot ;;
    shutdown) systemctl poweroff ;;
esac
