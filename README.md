# Hyprland Audio Switch 

> ℹ️ Omarchy had this built in, but I just didn't notice it: https://github.com/basecamp/omarchy/commits/dev/bin/omarchy-cmd-audio-switch

Simple one-button audio output switch for Hyprland.<br>
Toggle between speakers and headphones.

Works out of the box with the [cachyos-hyprland-settings](https://github.com/CachyOS/cachyos-hyprland-settings) package and configuration. <br>
(February 2025)

![Preview](preview.png)

This script is not officially affiliated with Hyprland.


## Requirements  

Required Hyprland configuration:
- **PipeWire**  
- **WirePlumber**  
- **(Optional)** [Mako](https://github.com/emersion/mako) for notifications  

## Setup  

1. **Copy the script**  
   Place the `hyprland-audio-switch.py` script in the following directory:  

   ```bash
   ~/.config/hypr/scripts/
   ```  

2. **Set permission for the script**  
   Allow the execution of `hyprland-audio-switch.py`:  

   ```bash
   chmod +x ~/.config/hypr/scripts/hyprland-audio-switch.py
   ```  



3. **Set a key bind in `hyprland.conf`**  
   Add the following line to your `hyprland.conf`:  
   ```ini
   bind = , XF86HomePage, exec, ~/.config/hypr/scripts/hyprland-audio-switch.py
   ```  
   Replace `XF86HomePage` with your preferred keybinding.


## Configuration  

### Skip Specific Audio Outputs  

If you want to exclude certain audio outputs from switching, edit this line in the script:  

```python
SKIP_SINK_NAMES = ["USB Audio S/PDIF Output", ""]
```  


Use the following command to get the names of your audio outputs ("Sinks"):  

```bash
wpctl status
```  

## (Optional) Notifications with Mako  

If you have Mako installed, you can enable or disable notifications by modifying this line in the script:  

```python
ENABLE_NOTIFICATIONS = True  
```

