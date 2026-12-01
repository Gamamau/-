#!/usr/bin/env python3
"""Wire remaining hard-coded ENT menu labels into the existing tr() system.

The script intentionally patches only exact, reviewed source fragments. It exits
with an error if upstream code no longer matches the expected version.
"""
from pathlib import Path
import re
import sys

PATCHES = {
    "EnhancedNativeTrainer/src/features/misc.cpp": [
        ("{\"Trainer Options\",",
         " {tr(\"MiscMenu.TrainerOptions\", \"Trainer Options\"),", 1),
        ("{\"HUD Settings\",",
         " {tr(\"MiscMenu.HUDSettings\", \"HUD Settings\"),", 1),
        ("{\"Radio Settings\",",
         " {tr(\"MiscMenu.RadioSettings\", \"Radio Settings\"),", 1),
        ("{\"No Wanted Music\",",
         " {tr(\"MiscMenu.NoWantedMusic\", \"No Wanted Music\"),", 1),
        ("{\"No Flight Music\",",
         " {tr(\"MiscMenu.NoFlightMusic\", \"No Flight Music\"),", 1),
        ("{\"No Police Scanner\",",
         " {tr(\"MiscMenu.NoPoliceScanner\", \"No Police Scanner\"),", 1),
        ("{\"No 'Mission Passed' Message\",",
         " {tr(\"MiscMenu.NoMissionPassedMessage\", \"No 'Mission Passed' Message\"),", 1),
        ("{\"First Person Stunt Jump Camera\",",
         " {tr(\"MiscMenu.FirstPersonStuntJumpCamera\", \"First Person Stunt Jump Camera\"),", 1),
        ("{\"No Stunt Jumps\",",
         " {tr(\"MiscMenu.NoStuntJumps\", \"No Stunt Jumps\"),", 1),
        ("{\"Fix Jittering Weapons In Mod Shops\",",
         " {tr(\"MiscMenu.FixJitteringWeaponsInModShops\", \"Fix Jittering Weapons In Mod Shops\"),", 1),
        ("{\"FPS Counter\",",
         " {tr(\"MiscMenu.FPSCounter\", \"FPS Counter\"),", 1),
        ("{\"Screen Filters\",",
         " {tr(\"MiscMenu.ScreenFilters\", \"Screen Filters\"),", 1),
        ("{\"Phone Settings\",",
         " {tr(\"MiscMenu.PhoneSettings\", \"Phone Settings\"),", 1),
        ("{\"Pause Menu Settings\",",
         " {tr(\"MiscMenu.PauseMenuSettings\", \"Pause Menu Settings\"),", 1),
        ("{\"Scripted Music\",",
         " {tr(\"MiscMenu.ScriptedMusic\", \"Scripted Music\"),", 1),
        ("{\"Cutscene Viewer\",",
         " {tr(\"MiscMenu.CutsceneViewer\", \"Cutscene Viewer\"),", 1),
        ("{\"Airbrake Menu\",",
         " {tr(\"MiscMenu.AirbrakeMenu\", \"Airbrake Menu\"),", 1),
        ("const std::string caption = \"Miscellaneous Options\";",
         "const std::string caption = tr(\"MiscMenu.MiscellaneousOptions\", \"Miscellaneous Options\");", 1),
        ("draw_generic_menu<int>(menuItems, &activeLineHotkeyConfig, \"Hotkey Config\", NULL, NULL, NULL);",
         "draw_generic_menu<int>(menuItems, &activeLineHotkeyConfig, tr(\"MiscMenu.HotkeySetup\", \"Hotkey Config\"), NULL, NULL, NULL);", 1),
        ("draw_generic_menu<int>(menuItems, nullptr, \"Trainer Menu Colors\", onconfirm_trainermenucolors_menu, nullptr, nullptr, nullptr);",
         "draw_generic_menu<int>(menuItems, nullptr, tr(\"MiscMenu.MenuColors\", \"Trainer Menu Colors\"), onconfirm_trainermenucolors_menu, nullptr, nullptr, nullptr);", 1),
        ("std::string result = show_keyboard(\"Enter Name Manually\", NULL);",
         "std::string keyboardTitle = tr(\"MiscMenu.EnterNameManually\", \"Enter Name Manually\");\n\t\tstd::string result = show_keyboard((char*)keyboardTitle.c_str(), NULL);", 1),
        ("draw_generic_menu<int>(menuItems, nullptr, \"View Cutscene\", onconfirm_misc_cutscene_menu, nullptr, nullptr, nullptr);",
         "draw_generic_menu<int>(menuItems, nullptr, tr(\"MiscMenu.ViewCutscene\", \"View Cutscene\"), onconfirm_misc_cutscene_menu, nullptr, nullptr, nullptr);", 1),
        ("draw_generic_menu<int>(menuItems, nullptr, \"Screen Filters\", onconfirm_misc_filters_menu, nullptr, nullptr, nullptr);",
         "draw_generic_menu<int>(menuItems, nullptr, tr(\"MiscMenu.ScreenFilters\", \"Screen Filters\"), onconfirm_misc_filters_menu, nullptr, nullptr, nullptr);", 1),
        ("draw_generic_menu<int>(menuItems, nullptr, \"Play Scripted Music\", onconfirm_misc_musicevent_menu, nullptr, nullptr, nullptr);",
         "draw_generic_menu<int>(menuItems, nullptr, tr(\"MiscMenu.PlayScriptedMusic\", \"Play Scripted Music\"), onconfirm_misc_musicevent_menu, nullptr, nullptr, nullptr);", 1),
        ("draw_generic_menu<int>(menuItems, nullptr, \"Freeze Radio to Station\", onconfirm_misc_freezeradio_menu, nullptr, nullptr, nullptr);",
         "draw_generic_menu<int>(menuItems, nullptr, tr(\"MiscMenu.FreezeRadioToStation\", \"Freeze Radio to Station\"), onconfirm_misc_freezeradio_menu, nullptr, nullptr, nullptr);", 1),
        ('const std::string caption = "Trainer Options";',
         'const std::string caption = tr("MiscMenu.TrainerOptions", "Trainer Options");', 1),
        ('const std::string caption = "Airbrake Menu Options";',
         'const std::string caption = tr("MiscMenu.AirbrakeMenuOptions", "Airbrake Menu Options");', 1),
        ('const std::string caption = "Pause Menu Settings Options";',
         'const std::string caption = tr("MiscMenu.PauseMenuSettingsOptions", "Pause Menu Settings Options");', 1),
        ('const std::string caption = "Phone Bill Options";',
         'const std::string caption = tr("MiscMenu.PhoneBillOptions", "Phone Bill Options");', 1),
        ('const std::string caption = "Use Phone While On Bike Options";',
         'const std::string caption = tr("MiscMenu.UsePhoneWhileOnBikeOptions", "Use Phone While On Bike Options");', 1),
        ('const std::string caption = "Phone Settings Options";',
         'const std::string caption = tr("MiscMenu.PhoneSettingsOptions", "Phone Settings Options");', 1),
        ('const std::string caption = "Radio Settings Options";',
         'const std::string caption = tr("MiscMenu.RadioSettingsOptions", "Radio Settings Options");', 1),
        ('const std::string caption = "HUD Settings Options";',
         'const std::string caption = tr("MiscMenu.HUDSettingsOptions", "HUD Settings Options");', 1),
    ],
    "EnhancedNativeTrainer/src/features/airbrake.cpp": [
        ("travelSpeedStr = \"Slow\";",
         "travelSpeedStr = tr(\"Common.Slow\", \"Slow\");", 1),
        ("travelSpeedStr = \"Fast\";",
         "travelSpeedStr = tr(\"Common.Fast\", \"Fast\");", 1),
        ("travelSpeedStr = \"Very Fast\";",
         "travelSpeedStr = tr(\"Common.VeryFast\", \"Very Fast\");", 1),
        ("airbrakeStatusLines[index++] = \"Default Airbrake Keys (change in XML):\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.DefaultAirbrakeKeys\", \"Default Airbrake Keys (change in XML):\");", 1),
        ("airbrakeStatusLines[index++] = \"Q/Z - Move Up/Down\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.MoveUpDown\", \"Q/Z - Move Up/Down\");", 1),
        ("airbrakeStatusLines[index++] = \"A/D - Rotate Left/Right\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.RotateLeftRight\", \"A/D - Rotate Left/Right\");", 1),
        ("airbrakeStatusLines[index++] = \"W/S - Move Forward/Back\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.MoveForwardBack\", \"W/S - Move Forward/Back\");", 1),
        ("airbrakeStatusLines[index++] = \"Space + A/D - Move Left/Right\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.SpaceADMoveLeftRight\", \"Space + A/D - Move Left/Right\");", 1),
        ("airbrakeStatusLines[index++] = \"Shift - Toggle Move Speed\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.ShiftToggleMoveSpeed\", \"Shift - Toggle Move Speed\");", 1),
        ("airbrakeStatusLines[index++] = \"T - Toggle Frozen Time\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.TToggleFrozenTime\", \"T - Toggle Frozen Time\");", 1),
        ("airbrakeStatusLines[index++] = \"H - Toggle This Help\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.HToggleThisHelp\", \"H - Toggle This Help\");", 1),
        ("airbrakeStatusLines[index++] = \"Default Controller Input:\";",
         "airbrakeStatusLines[index++] = tr(\"Common.DefaultControllerInput\", \"Default Controller Input:\");", 1),
        ("airbrakeStatusLines[index++] = \"Triggers - Move Up/Down\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.TriggersMoveUpDown\", \"Triggers - Move Up/Down\");", 1),
        ("airbrakeStatusLines[index++] = \"Left/Right Bumper - Rotate\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.LeftRightBumperRotate\", \"Left/Right Bumper - Rotate\");", 1),
        ("airbrakeStatusLines[index++] = \"A - Toggle Move Speed\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.AToggleMoveSpeed\", \"A - Toggle Move Speed\");", 1),
        ("airbrakeStatusLines[index++] = \"B - Toggle Frozen Time\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.BToggleFrozenTime\", \"B - Toggle Frozen Time\");", 1),
        ("airbrakeStatusLines[index++] = \"Mouse / Camera Controls (change in XML):\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.MouseCameraControls\", \"Mouse / Camera Controls (change in XML):\");", 1),
        ("airbrakeStatusLines[index++] = \"M - Toggle Mouse Control ON/OFF\";",
         "airbrakeStatusLines[index++] = tr(\"AirbrakeHelp.MToggleMouseControl\", \"M - Toggle Mouse Control ON/OFF\");", 1),
        ('const std::string caption = "Airbrake Mode";',
         'const std::string caption = tr("MiscMenu.AirbrakeMode", "Airbrake Mode");', 1),
    ],
    "EnhancedNativeTrainer/src/features/script.cpp": [
        ('std::string result_p = show_keyboard("Enter Name Manually", (char *)lastPowerWeapon.c_str());',
         'std::string keyboardTitle = tr("MiscMenu.EnterNameManually", "Enter Name Manually");\n\t\tstd::string result_p = show_keyboard((char*)keyboardTitle.c_str(), (char *)lastPowerWeapon.c_str());', 1),
        ('{"Player Data",', ' {tr("MainMenu.PlayerData", "Player Data"),', 1),
        ('{"Prison Break",', ' {tr("MainMenu.PrisonBreak", "Prison Break"),', 1),
        ("{\"Heal Player\",",
         " {tr(\"MainMenu.HealPlayer\", \"Heal Player\"),", 1),
        ("{\"Invincible\",",
         " {tr(\"MainMenu.Invincible\", \"Invincible\"),", 1),
        ("{\"No Fall Damage\",",
         " {tr(\"MainMenu.NoFallDamage\", \"No Fall Damage\"),", 1),
        ("{\"Fire Proof\",",
         " {tr(\"MainMenu.FireProof\", \"Fire Proof\"),", 1),
        ("{\"Add or Remove Cash\",",
         " {tr(\"MainMenu.AddOrRemoveCash\", \"Add or Remove Cash\"),", 1),
        ("{\"Player Appearance\",",
         " {tr(\"MainMenu.PlayerAppearance\", \"Player Appearance\"),", 1),
        ("{\"Wanted Level\",",
         " {tr(\"MainMenu.WantedLevel\", \"Wanted Level\"),", 1),
        ("{\"Wanted Level Settings\",",
         " {tr(\"MainMenu.WantedLevelSettings\", \"Wanted Level Settings\"),", 1),
        ("{\"Wanted Fugitive\",",
         " {tr(\"MainMenu.WantedFugitive\", \"Wanted Fugitive\"),", 1),
        ("{\"Player Movement Speed\",",
         " {tr(\"MainMenu.PlayerMovementSpeed\", \"Player Movement Speed\"),", 1),
        ("{\"Can Run In Apartments\",",
         " {tr(\"MainMenu.CanRunInApartments\", \"Can Run In Apartments\"),", 1),
        ("{\"Noiseless\",",
         " {tr(\"MainMenu.Noiseless\", \"Noiseless\"),", 1),
        ("{\"Invisibility\",",
         " {tr(\"MainMenu.Invisibility\", \"Invisibility\"),", 1),
        ("{\"Invisibility In Vehicle\",",
         " {tr(\"MainMenu.InvisibilityInVehicle\", \"Invisibility In Vehicle\"),", 1),
        ("{\"Night Vision\",",
         " {tr(\"MainMenu.NightVision\", \"Night Vision\"),", 1),
        ("{\"Thermal Vision\",",
         " {tr(\"MainMenu.ThermalVision\", \"Thermal Vision\"),", 1),
        ("{\"Ragdoll\",",
         " {tr(\"MainMenu.Ragdoll\", \"Ragdoll\"),", 1),
        ("{\"Player Can Be Headshot\",",
         " {tr(\"MainMenu.PlayerCanBeHeadshot\", \"Player Can Be Headshot\"),", 1),
        ("{\"No Scuba Gear Mask\",",
         " {tr(\"MainMenu.NoScubaGearMask\", \"No Scuba Gear Mask\"),", 1),
        ("{\"No Scuba Breathing Sound\",",
         " {tr(\"MainMenu.NoScubaBreathingSound\", \"No Scuba Breathing Sound\"),", 1),
        ("{\"Manual Respawn\",",
         " {tr(\"MainMenu.ManualRespawn\", \"Manual Respawn\"),", 1),
        ("{\"Instant Respawn On Death/Arrest\",",
         " {tr(\"MainMenu.InstantRespawnOnDeathArrest\", \"Instant Respawn On Death/Arrest\"),", 1),
        ("{\"First Person Death/Arrest Camera\",",
         " {tr(\"MainMenu.FirstPersonDeathArrestCamera\", \"First Person Death/Arrest Camera\"),", 1),
        ("{\"Animations\",",
         " {tr(\"MainMenu.Animations\", \"Animations\"),", 1),
        ("{\"Jedi Powers\",",
         " {tr(\"MainMenu.JediPowers\", \"Jedi Powers\"),", 1),
        ("{\"No Whistling For Taxi\",",
         " {tr(\"MainMenu.NoWhistlingForTaxi\", \"No Whistling For Taxi\"),", 1),
        ('const std::string caption = "Power Punch Options";',
         'const std::string caption = tr("MainMenu.PowerPunchOptions", "Power Punch Options");', 1),
        ('const std::string caption = "Player Data";',
         'const std::string caption = tr("MainMenu.PlayerData", "Player Data");', 1),
        ('const std::string caption = "Wanted Level Settings Options";',
         'const std::string caption = tr("MainMenu.WantedLevelSettingsOptions", "Wanted Level Settings Options");', 1),
        ('const std::string caption = "Wanted Fugitive Options";',
         'const std::string caption = tr("MainMenu.WantedFugitiveOptions", "Wanted Fugitive Options");', 1),
        ('const std::string caption = "Player Movement Speed Options";',
         'const std::string caption = tr("MainMenu.PlayerMovementSpeedOptions", "Player Movement Speed Options");', 1),
        ('const std::string caption = "Ragdoll Options";',
         'const std::string caption = tr("MainMenu.RagdollOptions", "Ragdoll Options");', 1),
        ('const std::string caption = "Prison Break Options";',
         'const std::string caption = tr("MainMenu.PrisonBreakOptions", "Prison Break Options");', 1),
        ('const std::string caption = "Jedi Powers Options";',
         'const std::string caption = tr("MainMenu.JediPowersOptions", "Jedi Powers Options");', 1),
        ('const std::string caption = "Player Options";',
         'const std::string caption = tr("MainMenu.PlayerOptions", "Player Options");', 1),
        ('std::string caption = "~HUD_COLOUR_MENU_YELLOW~Enhanced ~HUD_COLOUR_WHITE~Native Trainer ~HUD_COLOUR_GREY~Update " + VERSION_STRING;',
         'std::string caption = "~HUD_COLOUR_MENU_YELLOW~Enhanced ~HUD_COLOUR_WHITE~Native Trainer ~HUD_COLOUR_GREY~" + tr("MainMenu.Update", "Update ") + VERSION_STRING;', 1),
    ],
    "EnhancedNativeTrainer/src/features/vehicles.cpp": [
        ('const std::string caption = "Vehicle Control Options";',
         'const std::string caption = tr("VehicleMenu.VehicleControlOptions", "Vehicle Control Options");', 1),
        ('const std::string caption = "Speed And Altitude Options";',
         'const std::string caption = tr("VehicleMenu.SpeedAndAltitudeOptions", "Speed And Altitude Options");', 1),
        ('const std::string caption = "Vehicle Indicators Options";',
         'const std::string caption = tr("VehicleMenu.VehicleIndicatorsOptions", "Vehicle Indicators Options");', 1),
        ('const std::string caption = "Speed Limit Options";',
         'const std::string caption = tr("VehicleMenu.SpeedLimitOptions", "Speed Limit Options");', 1),
        ('const std::string caption = "RGB Settings";',
         'const std::string caption = tr("VehicleMenu.RGBSettings", "RGB Settings");', 1),
        ('const std::string caption = "Engine Damage Options";',
         'const std::string caption = tr("VehicleMenu.EngineDamageOptions", "Engine Damage Options");', 1),
        ('const std::string caption = "Car Thief Options";',
         'const std::string caption = tr("VehicleMenu.CarThiefOptions", "Car Thief Options");', 1),
        ('const std::string caption = "Fuel Consumption Options";',
         'const std::string caption = tr("VehicleMenu.FuelConsumptionOptions", "Fuel Consumption Options");', 1),
        ('const std::string caption = "Vehicle Tracking Options";',
         'const std::string caption = tr("VehicleMenu.VehicleTrackingOptions", "Vehicle Tracking Options");', 1),
        ('const std::string caption = "Road Laws Options";',
         'const std::string caption = tr("VehicleMenu.RoadLawsOptions", "Road Laws Options");', 1),
        ('const std::string caption = "Vehicle Options";',
         'const std::string caption = tr("VehicleMenu.VehicleOptions", "Vehicle Options");', 1),
    ],
    "EnhancedNativeTrainer/src/features/teleportation.cpp": [
        ('const std::string caption = "3D Marker Options";',
         'const std::string caption = tr("TeleportMenu.Marker3DOptions", "3D Marker Options");', 1),
        ('const std::string caption = "Chauffeur To Marker Options";',
         'const std::string caption = tr("TeleportMenu.ChauffeurToMarkerOptions", "Chauffeur To Marker Options");', 1),
        ('item->caption = MENU_LOCATION_CATEGORIES[i];',
         'item->caption = tr("TeleportMenu.Category." + MENU_LOCATION_CATEGORIES[i], MENU_LOCATION_CATEGORIES[i]);', 1),
        ('item->caption = VOV_LOCATIONS[categoryIndex][i].text;',
         'item->caption = tr("TeleportMenu.Location." + VOV_LOCATIONS[categoryIndex][i].text, VOV_LOCATIONS[categoryIndex][i].text);', 1),
        ('"Teleport Locations"',
         'tr("TeleportMenu.TeleportLocations", "Teleport Locations")', 2),
    ],
    "EnhancedNativeTrainer/src/features/bodyguards.cpp": [
        ('const std::string caption = "Mark On Map Options";',
         'const std::string caption = tr("BodyguardMenu.MarkOnMapOptions", "Mark On Map Options");', 1),
        ('const std::string caption = "Bodyguard Options";',
         'const std::string caption = tr("BodyguardMenu.BodyguardOptions", "Bodyguard Options");', 1),
        ('item->caption = "Texture #" + std::to_string(i);',
         'item->caption = tr("Common.TextureNumberPrefix", "Texture #") + std::to_string(i);', 1),
        ('item->caption = "Texture #" + std::to_string(i + 1);',
         'item->caption = tr("Common.TextureNumberPrefix", "Texture #") + std::to_string(i + 1);', 1),
        ('item->caption = "Drawable #" + std::to_string(i) + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(textures) + ")";',
         'item->caption = tr("Common.DrawableNumberPrefix", "Drawable #") + std::to_string(i) + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(textures) + ")";', 1),
        ('item->caption = "Slot " + std::to_string(compIndex + 1) + ": " + itemText + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(drawables) + ")";',
         'item->caption = tr("Common.SlotPrefix", "Slot ") + std::to_string(compIndex + 1) + ": " + itemText + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(drawables) + ")";', 2),
        ('item->caption = "Prop Item #" + std::to_string(i + 1);',
         'item->caption = tr("Common.PropItemNumberPrefix", "Prop Item #") + std::to_string(i + 1);', 1),
        ('label_caption = "Pistol 50";',
         'label_caption = tr("WeaponMenu.Pistol50", "Pistol 50");', 1),
    ],
    "EnhancedNativeTrainer/src/features/skins.cpp": [
        ('item->caption = "Texture #" + std::to_string(i);',
         'item->caption = tr("Common.TextureNumberPrefix", "Texture #") + std::to_string(i);', 1),
        ('item->caption = "Texture #" + std::to_string(i + 1);',
         'item->caption = tr("Common.TextureNumberPrefix", "Texture #") + std::to_string(i + 1);', 1),
        ('item->caption = "Drawable #" + std::to_string(i) + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(textures) + ")";',
         'item->caption = tr("Common.DrawableNumberPrefix", "Drawable #") + std::to_string(i) + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(textures) + ")";', 1),
        ('item->caption = "Slot " + std::to_string(compIndex + 1) + ": " + itemText + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(drawables) + ")";',
         'item->caption = tr("Common.SlotPrefix", "Slot ") + std::to_string(compIndex + 1) + ": " + itemText + " ~HUD_COLOUR_GREYLIGHT~(" + std::to_string(drawables) + ")";', 2),
        ('item->caption = "Prop Item #" + std::to_string(i + 1);',
         'item->caption = tr("Common.PropItemNumberPrefix", "Prop Item #") + std::to_string(i + 1);', 1),
    ],
    "EnhancedNativeTrainer/src/features/weapons.cpp": [
        ('const std::string caption = "Cop Weapons Options";',
         'const std::string caption = tr("WeaponMenu.CopWeaponsOptions", "Cop Weapons Options");', 1),
        ('\tconst std::string caption = "Peds Don\'t Like Weapons Options";',
         '\tconst std::string caption = tr("WeaponMenu.PedsDontLikeWeaponsOptions", "Peds Don\'t Like Weapons Options");', 1),
        ('const std::string caption = "Weapon Options";',
         'const std::string caption = tr("WeaponMenu.WeaponOptions", "Weapon Options");', 1),
        ('label_caption = "Pistol 50";',
         'label_caption = tr("WeaponMenu.Pistol50", "Pistol 50");', 1),
    ],
    "EnhancedNativeTrainer/src/features/world.cpp": [
        ('const std::string caption = "Weather Settings";',
         'const std::string caption = tr("WorldMenu.WeatherSettings", "Weather Settings");', 1),
        ('const std::string caption = "Weather Options";',
         'const std::string caption = tr("WorldMenu.WeatherOptions", "Weather Options");', 1),
        ('const std::string caption = "Clouds Options";',
         'const std::string caption = tr("WorldMenu.CloudsOptions", "Clouds Options");', 1),
        ('const std::string caption = "World Options";',
         'const std::string caption = tr("WorldMenu.WorldOptions", "World Options");', 1),
        ('''set_status_text(tr("WorldMenu.WeatherPrefix", "Weather: ") + choice.caption);''',
         '''set_status_text(tr("WorldMenu.WeatherPrefix", "Weather: ") + tr_menu_text(choice.caption));''', 1),
        ('''set_status_text(tr("WorldMenu.CloudsFrozenAtPrefix", "Clouds frozen at: ") + lastCloudsName);''',
         '''set_status_text(tr("WorldMenu.CloudsFrozenAtPrefix", "Clouds frozen at: ") + tr_menu_text(lastCloudsName));''', 1),
        ('''set_status_text(tr("WorldMenu.CloudsPrefix", "Clouds: ") + choice.caption);''',
         '''set_status_text(tr("WorldMenu.CloudsPrefix", "Clouds: ") + tr_menu_text(choice.caption));''', 1),
    ],
    "EnhancedNativeTrainer/src/features/propplacement.cpp": [
        ('const std::string caption = "Object Placement";',
         'const std::string caption = tr("PropsMenu.ObjectPlacement", "Object Placement");', 1),
    ],
    "EnhancedNativeTrainer/src/features/time.cpp": [
        ('const std::string caption = "Time Options";',
         'const std::string caption = tr("TimeMenu.TimeOptions", "Time Options");', 1),
    ],
    "EnhancedNativeTrainer/src/features/anims.cpp": [
        ('char* caption;', 'std::string caption;', 1),
        ('caption = "Facial Anims";',
         'caption = tr("AnimsMenu.FacialAnims", "Facial Anims");', 1),
        ('caption = "Player Anims";',
         'caption = tr("AnimsMenu.PlayerAnims", "Player Anims");', 1),
        ('menuCaption = "Human Scenarios";',
         'menuCaption = tr("AnimsMenu.HumanScenarios", "Human Scenarios");', 1),
        ('menuCaption = "Animal Scenarios";',
         'menuCaption = tr("AnimsMenu.AnimalScenarios", "Animal Scenarios");', 1),
        ('menuCaption = "Movement Clipsets";',
         'menuCaption = tr("AnimsMenu.MovementClipsets", "Movement Clipsets");', 1),
    ],
    "EnhancedNativeTrainer/src/features/interior_customization.cpp": [
        ('state.def->shellLocationName, NULL, NULL, NULL, interior_customization_menu_interrupt',
         'tr_interior(state.def->shellLocationName), NULL, NULL, NULL, interior_customization_menu_interrupt', 1),
    ],
}


# Additional standalone submenu headings and picker titles found during the full source audit.
EXTRA_PATCHES = {
    "EnhancedNativeTrainer/src/features/anims.cpp": [
        ('''\tdraw_generic_menu<int>(menuItems, 0, "Animation Types", onconfirm_anim_top_menu, NULL, NULL, NULL);''',
         '''\tdraw_generic_menu<int>(menuItems, 0, tr("AnimsMenu.AnimationTypes", "Animation Types"), onconfirm_anim_top_menu, NULL, NULL, NULL);''', 1),
        ('''\tbool result = draw_generic_menu<int>(menuItems, &activeScenarioLineIndex[0], "Scenarios", onconfirm_scenarios_menu_l1, NULL, NULL, NULL);''',
         '''\tbool result = draw_generic_menu<int>(menuItems, &activeScenarioLineIndex[0], tr("AnimsMenu.Scenarios", "Scenarios"), onconfirm_scenarios_menu_l1, NULL, NULL, NULL);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/props.cpp": [
        ('''\tdraw_generic_menu<int>(menuItems, &propCategorySelection, "Object Categories", onconfirm_prop_category, NULL, NULL, NULL);''',
         '''\tdraw_generic_menu<int>(menuItems, &propCategorySelection, tr("PropsMenu.ObjectCategories", "Object Categories"), onconfirm_prop_category, NULL, NULL, NULL);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, &prop_spawnopt_selection, "New Object Options", NULL, NULL, NULL, NULL);''',
         '''\tdraw_generic_menu<int>(menuItems, &prop_spawnopt_selection, tr("PropsMenu.NewObjectOptions", "New Object Options"), NULL, NULL, NULL, NULL);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, &prop_menu_selection, "Objects", onconfirm_prop_menu, NULL, NULL, NULL);''',
         '''\tdraw_generic_menu<int>(menuItems, &prop_menu_selection, tr("PropsMenu.Objects", "Objects"), onconfirm_prop_menu, NULL, NULL, NULL);''', 1),
        ('''\t\tdraw_generic_menu<int>(menuItems, &menu_spawned_instance_index, "Spawned Instances", onconfirm_prop_instance_menu, onhighlight_prop_instance_menu, NULL, prop_instance_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, &menu_spawned_instance_index, tr("PropsMenu.SpawnedInstances", "Spawned Instances"), onconfirm_prop_instance_menu, onhighlight_prop_instance_menu, NULL, prop_instance_menu_interrupt);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, &singleInstanceMenuIndex, "Object Options", onconfirm_prop_single_instance_menu, NULL, NULL, NULL);''',
         '''\tdraw_generic_menu<int>(menuItems, &singleInstanceMenuIndex, tr("PropsMenu.ObjectOptions", "Object Options"), onconfirm_prop_single_instance_menu, NULL, NULL, NULL);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, &explosionSelection, "Explosions", onconfirm_prop_explosion, NULL, NULL, NULL);''',
         '''\tdraw_generic_menu<int>(menuItems, &explosionSelection, tr("PropsMenu.Explosions", "Explosions"), onconfirm_prop_explosion, NULL, NULL, NULL);''', 1),
        ('''\t\tdraw_generic_menu<int>(menuItems, 0, "Saved Object Sets", onconfirm_savedprops_menu, NULL, NULL, props_save_slots_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, 0, tr("PropsMenu.SavedObjectSets", "Saved Object Sets"), onconfirm_savedprops_menu, NULL, NULL, props_save_slots_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/skins.cpp": [
        ('''\tdraw_generic_menu<int>(menuItems, &currentTexture, "Available Textures", onconfirm_skinchanger_texture_menu, onhighlight_skinchanger_texture_menu, onexit_skinchanger_texture_menu);''',
         '''\tdraw_generic_menu<int>(menuItems, &currentTexture, tr("SkinsMenu.AvailableTextures", "Available Textures"), onconfirm_skinchanger_texture_menu, onhighlight_skinchanger_texture_menu, onexit_skinchanger_texture_menu);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, &currentDrawable, "Available Drawables", onconfirm_skinchanger_drawable_menu, onhighlight_skinchanger_drawable_menu, onexit_skinchanger_drawable_menu);''',
         '''\tdraw_generic_menu<int>(menuItems, &currentDrawable, tr("SkinsMenu.AvailableDrawables", "Available Drawables"), onconfirm_skinchanger_drawable_menu, onhighlight_skinchanger_drawable_menu, onexit_skinchanger_drawable_menu);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &skinDetailMenuIndex, "Skin Details", onconfirm_skinchanger_detail_menu, onhighlight_skinchanger_detail_menu, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &skinDetailMenuIndex, tr("SkinsMenu.SkinDetails", "Skin Details"), onconfirm_skinchanger_detail_menu, onhighlight_skinchanger_detail_menu, NULL);''', 1),
        ('''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[0], "Player Appearance", onconfirm_skinchanger_choices_players, NULL, NULL);''',
         '''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[0], tr("SkinsMenu.PlayerAppearance", "Player Appearance"), onconfirm_skinchanger_choices_players, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[0], "Online NPC Skins", onconfirm_skinchanger_choices_online_npc, NULL, NULL);''',
         '''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[0], tr("SkinsMenu.OnlineNPCSkins", "Online NPC Skins"), onconfirm_skinchanger_choices_online_npc, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[1], "Animal Skins", onconfirm_skinchanger_choices_animals, NULL, NULL);''',
         '''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[1], tr("SkinsMenu.AnimalSkins", "Animal Skins"), onconfirm_skinchanger_choices_animals, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[2], "General Skins", onconfirm_skinchanger_choices_misc, NULL, NULL);''',
         '''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[2], tr("SkinsMenu.GeneralSkins", "General Skins"), onconfirm_skinchanger_choices_misc, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[3], "Test Skins", onconfirm_skinchanger_choices_test, NULL, NULL);''',
         '''\treturn draw_generic_menu<std::string>(menuItems, &skinTypesMenuPositionMemory[3], tr("SkinsMenu.TestSkins", "Test Skins"), onconfirm_skinchanger_choices_test, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &skinCategoryPosition, "Skin Categories", onconfirm_skinchanger_category_menu, NULL, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &skinCategoryPosition, tr("SkinsMenu.SkinCategories", "Skin Categories"), onconfirm_skinchanger_category_menu, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &activeLineIndexSkinChanger, "Player Skin Options", onconfirm_skinchanger_menu, NULL, NULL); // skinMainMenuPosition''',
         '''\treturn draw_generic_menu<int>(menuItems, &activeLineIndexSkinChanger, tr("SkinsMenu.PlayerSkinOptions", "Player Skin Options"), onconfirm_skinchanger_menu, NULL, NULL); // skinMainMenuPosition''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &lastTexturePosition, "Available Textures", onconfirm_props_texture_menu, onhighlight_props_texture_menu, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &lastTexturePosition, tr("SkinsMenu.AvailableTextures", "Available Textures"), onconfirm_props_texture_menu, onhighlight_props_texture_menu, NULL);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &skinPropsDrawablePosition[skinPropsCategoryValue], "Available Props", onconfirm_props_drawable_menu, onhighlight_props_drawable_menu, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &skinPropsDrawablePosition[skinPropsCategoryValue], tr("SkinsMenu.AvailableProps", "Available Props"), onconfirm_props_drawable_menu, onhighlight_props_drawable_menu, NULL);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &skinPropsMenuPosition, "Prop Categories", onconfirm_props_menu, NULL, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &skinPropsMenuPosition, tr("SkinsMenu.PropCategories", "Prop Categories"), onconfirm_props_menu, NULL, NULL);''', 1),
        ('''\t\tdraw_generic_menu<int>(menuItems, 0, "Saved Skins", onconfirm_savedskin_menu, NULL, NULL, skin_save_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, 0, tr("SkinsMenu.SavedAppearances", "Saved Skins"), onconfirm_savedskin_menu, NULL, NULL, skin_save_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/time.cpp": [
        ('''\t\tdraw_generic_menu<int>(menuItems, nullptr, "Time Settings", onconfirm_time_flowrate_menu, nullptr, nullptr, flowtime_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, nullptr, tr("TimeMenu.TimeSettings", "Time Settings"), onconfirm_time_flowrate_menu, nullptr, nullptr, flowtime_menu_interrupt);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, nullptr, "Set Time To ", onconfirm_time_set_menu, nullptr, nullptr, nullptr);''',
         '''\tdraw_generic_menu<int>(menuItems, nullptr, tr("TimeMenu.SetTimeToPreset", "Set Time To "), onconfirm_time_set_menu, nullptr, nullptr, nullptr);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/tyresmokemenu.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, &colIndex, "Choose Tire Smoke Color", onconfirm_smoke_selection, onhighlight_smoke_selection, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, &colIndex, tr("VehModMenu.ChooseTireSmokeColor", "Choose Tire Smoke Color"), onconfirm_smoke_selection, onhighlight_smoke_selection, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/vehicle_weapons.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, 0, "Plane Bomb Options", onconfirm_veh_weapons_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, 0, tr("VehicleMenu.PlaneBombOptions", "Plane Bomb Options"), onconfirm_veh_weapons_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/vehmod_interiorcols.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, &colIndex, "Choose Dash Color", onconfirm_dash_colour_selection, onhighlight_dash_colour_selection, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, &colIndex, tr("VehModMenu.ChooseDashColor", "Choose Dash Color"), onconfirm_dash_colour_selection, onhighlight_dash_colour_selection, NULL, vehicle_menu_interrupt);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &colIndex, "Choose Trim Color", onconfirm_trim_colour_selection, onhighlight_trim_colour_selection, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, &colIndex, tr("VehModMenu.ChooseTrimColor", "Choose Trim Color"), onconfirm_trim_colour_selection, onhighlight_trim_colour_selection, NULL, vehicle_menu_interrupt);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, 0, "Interior Colors", onconfirm_trim_colour_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, 0, tr("VehModMenu.InteriorColors", "Interior Colors"), onconfirm_trim_colour_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/vehmodmenu.cpp": [
        ('''\tstd::string caption = "All Wheels";''',
         '''\tstd::string caption = tr("VehModMenu.AllWheels", "All Wheels");''', 1),
        ('''\t\tcaption = "Front Wheels";''',
         '''\t\tcaption = tr("VehModMenu.FrontWheels", "Front Wheels");''', 1),
        ('''\t\tcaption = "Rear Wheels";''',
         '''\t\tcaption = tr("VehModMenu.RearWheels", "Rear Wheels");''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, &modChoiceMenuIndex, "Engine Sounds List", onconfirm_vehmod_category_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\tdraw_generic_menu<int>(menuItems, &modChoiceMenuIndex, tr("VehModMenu.EngineSoundsList", "Engine Sounds List"), onconfirm_vehmod_category_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, NULL, "Custom Engine Power Multiplier", onconfirm_vehmod_category_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\tdraw_generic_menu<int>(menuItems, NULL, tr("VehModMenu.CustomEnginePowerMultiplier", "Custom Engine Power Multiplier"), onconfirm_vehmod_category_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
        ('''\tconst std::string caption = "Vehicle Mod Options";''',
         '''\tconst std::string caption = tr("VehModMenu.VehicleModOptions", "Vehicle Mod Options");''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, 0, "Vehicle Mods", onconfirm_vehmod_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\tdraw_generic_menu<int>(menuItems, 0, tr("VehModMenu.VehicleMods", "Vehicle Mods"), onconfirm_vehmod_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/weapons.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, &weaponSelectionIndex, "Weapon Categories", onconfirm_weaponlist_menu, NULL, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &weaponSelectionIndex, tr("WeaponMenu.WeaponCategories", "Weapon Categories"), onconfirm_weaponlist_menu, NULL, NULL);''', 1),
        ('''\t\tdraw_generic_menu<int>(menuItems, 0, "Saved Weapons", onconfirm_weapon_save_menu, NULL, NULL, weapon_save_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, 0, tr("WeaponMenu.SavedWeapons", "Saved Weapons"), onconfirm_weapon_save_menu, NULL, NULL, weapon_save_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/neonlightsmenu.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, &colIndex, "Choose Neon Lights Color", onconfirm_neon_lights_selection, onhighlight_neon_lights_selection, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, &colIndex, tr("NeonMenu.ChooseNeonLightsColor", "Choose Neon Lights Color"), onconfirm_neon_lights_selection, onhighlight_neon_lights_selection, NULL, vehicle_menu_interrupt);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &menuIndex, "Neon Lights", onconfirm_neon_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, &menuIndex, tr("NeonMenu.NeonLights", "Neon Lights"), onconfirm_neon_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/paintmenu.cpp": [
        ('''\treturn draw_generic_menu<float>(menuItems, 0, "Paint Fade", onconfirm_paintfade, onhighlight_paintfade, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<float>(menuItems, 0, tr("PaintMenu.PaintFade", "Paint Fade"), onconfirm_paintfade, onhighlight_paintfade, NULL, vehicle_menu_interrupt);''', 1),
        ('''\treturn draw_generic_menu<float>(menuItems, 0, "Dirt Level", onconfirm_paintdirt, onhighlight_paintdirt, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<float>(menuItems, 0, tr("PaintMenu.DirtLevel", "Dirt Level"), onconfirm_paintdirt, onhighlight_paintdirt, NULL, vehicle_menu_interrupt);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &currentSelection, "Liveries", onconfirm_livery, onhighlight_livery, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, &currentSelection, tr("PaintMenu.Liveries", "Liveries"), onconfirm_livery, onhighlight_livery, NULL, vehicle_menu_interrupt);''', 1),
        ('''\t\tdraw_generic_menu<int>(menuItems, 0, "Saved Colour Sets", onconfirm_veh_savedcolor_menu, NULL, NULL, veh_colour_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, 0, tr("PaintMenu.SavedColourSets", "Saved Colour Sets"), onconfirm_veh_savedcolor_menu, NULL, NULL, veh_colour_menu_interrupt);''', 1),
        ('''\tdraw_generic_menu<int>(menuItems, NULL, "Random Colour", onconfirm_randcolour_category_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\tdraw_generic_menu<int>(menuItems, NULL, tr("PaintMenu.RandomColour", "Random Colour"), onconfirm_randcolour_category_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, 0, "Choose Which Part To Paint", onconfirm_paint_menu, NULL, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, 0, tr("PaintMenu.ChooseWhichPartToPaint", "Choose Which Part To Paint"), onconfirm_paint_menu, NULL, NULL, vehicle_menu_interrupt);''', 1),
        ('''\trval = draw_generic_menu<int>(menuItems, NULL, "Choose Paint Type", onconfirm_paint_menu_type, NULL, NULL, vehicle_menu_interrupt);''',
         '''\trval = draw_generic_menu<int>(menuItems, NULL, tr("PaintMenu.ChoosePaintType", "Choose Paint Type"), onconfirm_paint_menu_type, NULL, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/vehicles.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, &vehSeatIndexMenuIndex, "Seat Options", onconfirm_seat_menu, NULL, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, &vehSeatIndexMenuIndex, tr("VehicleMenu.SeatOptions", "Seat Options"), onconfirm_seat_menu, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, 0, "Fuel Bar Colour", onconfirm_fuel_colour_menu, NULL, NULL);''',
         '''\treturn draw_generic_menu<int>(menuItems, 0, tr("VehicleMenu.FuelBarColour", "Fuel Bar Colour"), onconfirm_fuel_colour_menu, NULL, NULL);''', 1),
        ('''\treturn draw_generic_menu<int>(menuItems, &activeLineIndexCarSpawnMenu, "Vehicle Categories", onconfirm_spawn_menu_cars, nullptr, nullptr, nullptr);''',
         '''\treturn draw_generic_menu<int>(menuItems, &activeLineIndexCarSpawnMenu, tr("VehicleMenu.VehicleCategories", "Vehicle Categories"), onconfirm_spawn_menu_cars, nullptr, nullptr, nullptr);''', 1),
        ('''\t\tdraw_generic_menu<int>(menuItems, 0, "Saved Vehicles", onconfirm_savedveh_menu, NULL, NULL, vehicle_save_menu_interrupt);''',
         '''\t\tdraw_generic_menu<int>(menuItems, 0, tr("VehicleMenu.SavedVehicles", "Saved Vehicles"), onconfirm_savedveh_menu, NULL, NULL, vehicle_save_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/features/xenonColourMenu.cpp": [
        ('''\treturn draw_generic_menu<int>(menuItems, 0, "Choose Xenon Color", onconfirm_xenon_selection, onhighlight_xenon_selection, NULL, vehicle_menu_interrupt);''',
         '''\treturn draw_generic_menu<int>(menuItems, 0, tr("VehModMenu.ChooseXenonColor", "Choose Xenon Color"), onconfirm_xenon_selection, onhighlight_xenon_selection, NULL, vehicle_menu_interrupt);''', 1),
    ],
    "EnhancedNativeTrainer/src/io/translation.cpp": [
        ('''\t\t// getline on a \\r\\n file leaves a trailing \\r - trim() below handles that too, but
\t\t// strip it first so an all-whitespace-after-\\r line isn't mistaken for having content.
\t\tline = trim(line);
\t\tif(line.empty() || line[0] == ';' || line[0] == '#' || line[0] == '[') continue;

\t\tsize_t eq = line.find('=');
\t\tif(eq == std::string::npos) continue;

\t\tstd::string key = trim(line.substr(0, eq));
\t\tstd::string value = trim(line.substr(eq + 1));''',
         '''\t\t// Preserve leading/trailing spaces in values: translated prefixes and suffixes rely on them.
\t\t// Strip only CR from CRLF files; do not trim the value itself.
\t\tif(!line.empty() && line.back() == '\\r') line.pop_back();
\t\tstd::string trimmedLine = trim(line);
\t\tif(trimmedLine.empty() || trimmedLine[0] == ';' || trimmedLine[0] == '#' || trimmedLine[0] == '[') continue;

\t\tsize_t eq = line.find('=');
\t\tif(eq == std::string::npos) continue;

\t\tstd::string key = trim(line.substr(0, eq));
\t\tstd::string value = line.substr(eq + 1);''', 1),
    ],
}
# Translate two static option labels that were still bypassing tr().

# Translate additional hardcoded menu captions centrally at render time.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/io/translation.h", []).append((
    """std::string tr(const std::string& key, const std::string& englishDefault);""",
    """std::string tr(const std::string& key, const std::string& englishDefault);

// Translate a known hardcoded menu caption or option label without changing its internal value.
std::string tr_menu_text(const std::string& englishText);""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/io/translation.cpp", []).append((
    """	// Never seen this key before - register it so translation.ini is self-documenting.
	translations.emplace(key, englishDefault);
	save_translations();
	return englishDefault;
}""",
    """	// Never seen this key before - register it so translation.ini is self-documenting.
	translations.emplace(key, englishDefault);
	save_translations();
	return englishDefault;
}

std::string tr_menu_text(const std::string& englishText){
	static const std::map<std::string, std::string> menuTextKeys = {
		{"People Effects", "AreaEffectMenu.PeopleEffects"},
		{"Vehicle Effects", "AreaEffectMenu.VehicleEffects"},
		{"Peds Angry Options", "AreaEffectMenu.PedsAngryOptions"},
		{"Peds Weapons Options", "AreaEffectMenu.PedsWeaponsOptions"},
		{"Only Men Are Angry", "AreaEffectMenu.OnlyMenAreAngry"},
		{"Only Women Are Angry", "AreaEffectMenu.OnlyWomenAreAngry"},
		{"OFF", "Common.Off"},
		{"ON", "Common.On"},
		{"Always", "Common.Always"},
		{"Never", "Common.Never"},
		{"Normal", "Common.Normal"},
		{"Big", "Common.Big"},
		{"Full", "Common.Full"},
		{"ALL", "Common.All"},
		{"Hold", "Common.Hold"},
		{"Manually", "Common.Manually"},
		{"Default", "WeaponMenu.Default"},
		{"DEFAULT", "WeaponMenu.Default"},
		{"Yes", "Common.Yes"},
		{"No", "Common.No"},
		{"Simple", "WorldMenu.Simple"},
		{"Advanced", "WorldMenu.Advanced"},
		{"Symbol", "TeleportMenu.Symbol"},
		{"Column", "TeleportMenu.Column"},
		{"Restore Character", "SkinsMenu.RestoreCharacter"},
		{"Saved Character Only", "SkinsMenu.SavedCharacterOnly"},
		{"Restore On Respawn", "SkinsMenu.RestoreOnRespawn"},
		{"Reset Weather", "WorldMenu.ResetWeather"},
		{"Extra Sunny", "WorldMenu.ExtraSunny"},
		{"Clear", "WorldMenu.ClearWeather"},
		{"Cloudy", "WorldMenu.Cloudy"},
		{"Smog", "WorldMenu.Smog"},
		{"Foggy", "WorldMenu.Foggy"},
		{"Overcast", "WorldMenu.Overcast"},
		{"Rain", "WorldMenu.Rain"},
		{"Stormy", "WorldMenu.Stormy"},
		{"Clearing", "WorldMenu.Clearing"},
		{"Neutral", "WorldMenu.Neutral"},
		{"Snow", "WorldMenu.Snow"},
		{"Blizzard", "WorldMenu.Blizzard"},
		{"Light Snow", "WorldMenu.LightSnow"},
		{"Christmas", "WorldMenu.Christmas"},
		{"Halloween", "WorldMenu.Halloween"},
		{"Rain Halloween", "WorldMenu.RainHalloween"},
		{"Snow Halloween", "WorldMenu.SnowHalloween"},
		{"Freeze Clouds", "WorldMenu.FreezeClouds"},
		{"No Clouds", "WorldMenu.NoClouds"},
		{"Altostratus", "WorldMenu.Altostratus"},
		{"Cirrocumulus", "WorldMenu.Cirrocumulus"},
		{"Cirrus", "WorldMenu.Cirrus"},
		{"Clear 01", "WorldMenu.Clear01"},
		{"Cloudy 01", "WorldMenu.Cloudy01"},
		{"Contrails", "WorldMenu.Contrails"},
		{"Horizon", "WorldMenu.Horizon"},
		{"Horizonband 1", "WorldMenu.Horizonband1"},
		{"Horizonband 2", "WorldMenu.Horizonband2"},
		{"Horizonband 3", "WorldMenu.Horizonband3"},
		{"Horsey", "WorldMenu.Horsey"},
		{"Nimbus", "WorldMenu.Nimbus"},
		{"Puffs", "WorldMenu.Puffs"},
		{"Shower", "WorldMenu.Shower"},
		{"Snowy 01", "WorldMenu.Snowy01"},
		{"Stormy 01", "WorldMenu.Stormy01"},
		{"Stratoscumulus", "WorldMenu.Stratoscumulus"},
		{"Stripey", "WorldMenu.Stripey"},
		{"Wispy", "WorldMenu.Wispy"},
		{"Circle Around Leader", "BodyguardMenu.CircleAroundLeader"},
		{"Line With Leader At Center", "BodyguardMenu.LineWithLeaderAtCenter"},
		{"When Menu Is Open", "BodyguardMenu.WhenMenuIsOpen"},
		{"Chop", "BodyguardMenu.AnimalChop"},
		{"German Shepherd", "BodyguardMenu.AnimalGermanShepherd"},
		{"Husky", "BodyguardMenu.AnimalHusky"},
		{"Mountain Lion", "BodyguardMenu.AnimalMountainLion"},
		{"Panther", "BodyguardMenu.AnimalPanther"},
		{"Retriever", "BodyguardMenu.AnimalRetriever"},
		{"Head/Face", "SkinsMenu.HeadFace"},
		{"Beard/Mask", "SkinsMenu.BeardMask"},
		{"Hair/Hat", "SkinsMenu.HairHat"},
		{"Top", "SkinsMenu.Top"},
		{"Legs", "SkinsMenu.Legs"},
		{"Accessory/Gloves", "SkinsMenu.AccessoryGloves"},
		{"Accessory/Shoes", "SkinsMenu.AccessoryShoes"},
		{"Accessory", "SkinsMenu.Accessory"},
		{"Badges", "SkinsMenu.Badges"},
		{"Shirt/Jacket", "SkinsMenu.ShirtJacket"},
		{"Hats/Masks/Helmets", "SkinsMenu.HatsMasksHelmets"},
		{"Glasses", "SkinsMenu.Glasses"},
		{"Available Textures", "SkinsMenu.AvailableTextures"},
		{"Available Drawables", "SkinsMenu.AvailableDrawables"},
		{"Skin Details", "SkinsMenu.SkinDetails"},
		{"Time Settings", "TimeMenu.TimeSettings"},
		{"Set Time To ", "TimeMenu.SetTimeTo"},
		{"Choose Tire Smoke Color", "VehModMenu.ChooseTireSmokeColor"},
		{"Choose Dash Color", "VehModMenu.ChooseDashColor"},
		{"Choose Trim Color", "VehModMenu.ChooseTrimColor"},
		{"Interior Colors", "VehModMenu.InteriorColors"},
		{"Weapon Categories", "WeaponMenu.WeaponCategories"},
		{"Saved Weapons", "WeaponMenu.SavedWeapons"},
		{"Saved Skins", "SkinsMenu.SavedSkins"},
		{"Skin Categories", "SkinsMenu.SkinCategories"},
		{"Player Appearance", "SkinsMenu.PlayerAppearance"},
		{"Online NPC Skins", "SkinsMenu.OnlineNPCSkins"},
		{"General Skins", "SkinsMenu.GeneralSkins"},
		{"Test Skins", "SkinsMenu.TestSkins"},
		{"Player Skin Options", "SkinsMenu.PlayerSkinOptions"},
		{"Animation Types", "AnimsMenu.AnimationTypes"},
		{"Scenarios", "AnimsMenu.Scenarios"},
		{"Available Props", "SkinsMenu.AvailableProps"},
		{"Prop Categories", "SkinsMenu.PropCategories"},
		{"Animal Skins", "SkinsMenu.AnimalSkins"},
		{"Player Skins", "BodyguardMenu.PlayerSkins"},
		{"NPC Skins", "BodyguardMenu.NPCSkins"},
		{"Online Skins", "BodyguardMenu.OnlineSkins"},
		{"Bodyguard Skins", "BodyguardMenu.BodyguardSkins"},
		{"Saved Bodyguards", "BodyguardMenu.SavedBodyguards"},
		{"Choose Bodyguard Weapons", "BodyguardMenu.ChooseBodyguardWeapons"},
		{"Hotkey Config", "MiscMenu.HotkeySetup"},
		{"Trainer Menu Colors", "MiscMenu.MenuColors"},
		{"View Cutscene", "MiscMenu.ViewCutscene"},
		{"Screen Filters", "MiscMenu.ScreenFilters"},
		{"Play Scripted Music", "MiscMenu.PlayScriptedMusic"},
		{"Freeze Radio to Station", "MiscMenu.FreezeRadioToStation"},
		{"For Bikes Only", "MiscMenu.ForBikesOnly"},
		{"Page Scrolling", "MiscMenu.PageScrolling"},
		{"Fast Scroll", "MiscMenu.FastScroll"},
		{"On Release", "MiscMenu.OnRelease"},
		{"On Press", "MiscMenu.OnPress"},
		{"Via 'Next Radio Track'", "MiscMenu.ViaNextRadioTrack"},
		{"Michael's", "MiscMenu.PhoneMichael"},
		{"Trevor's", "MiscMenu.PhoneTrevor"},
		{"Franklin's", "MiscMenu.PhoneFranklin"},
		{"Military", "MiscMenu.PhoneMilitary"},
		{"Prologue", "MiscMenu.PhonePrologue"},
		{"Only When Already Moving", "VehicleMenu.OnlyWhenAlreadyMoving"},
		{"Nothing Can Stop Me", "VehicleMenu.NothingCanStopMe"},
		{"Fastest In The World", "VehicleMenu.FastestInTheWorld"},
		{"Manual Only", "VehicleMenu.ManualOnly"},
		{"Daytime Only", "VehicleMenu.DaytimeOnly"},
		{"Hold Exit To Kill Engine", "VehicleMenu.HoldExitToKillEngine"},
		{"Street Kid", "VehicleMenu.StreetKid"},
		{"Professional", "VehicleMenu.Professional"},
		{"Mech. Only", "VehicleMenu.MechOnly"},
		{"Mech. + Visual", "VehicleMenu.MechPlusVisual"},
		{"Mech. + Vis. + Cosmetic", "VehicleMenu.MechPlusVisualCosmetic"},
		{"Both Colours", "VehicleMenu.BothColours"},
		{"Primary Colour Only", "VehicleMenu.PrimaryColourOnly"},
		{"Secondary Colour Only", "VehicleMenu.SecondaryColourOnly"},
		{"Front Left Door", "VehicleMenu.DoorFrontLeft"},
		{"Front Right Door", "VehicleMenu.DoorFrontRight"},
		{"Rear Left Door", "VehicleMenu.DoorRearLeft"},
		{"Rear Right Door", "VehicleMenu.DoorRearRight"},
		{"Hood", "VehicleMenu.DoorHood"},
		{"Trunk ", "VehicleMenu.DoorTrunk"},
		{"Trunk 2", "VehicleMenu.DoorTrunk2"},
		{"Driver", "VehicleMenu.Driver"},
		{"Front Passenger", "VehicleMenu.FrontPassenger"},
		{"Below Radar", "FuelMenu.BelowRadar"},
		{"Above Radar", "FuelMenu.AboveRadar"},
		{"On The Left Of Radar", "FuelMenu.OnTheLeftOfRadar"},
		{"On The Right Of Radar", "FuelMenu.OnTheRightOfRadar"},
		{"Everywhere", "FuelMenu.Everywhere"},
		{"On Radar Only", "FuelMenu.OnRadarOnly"},
		{"If Phone In Hand Only", "FuelMenu.IfPhoneInHandOnly"},
		{"Via Hotkey", "WeaponMenu.ViaHotkey"},
		{"Night Vision", "WeaponMenu.NightVision"},
		{"Thermal Vision", "WeaponMenu.ThermalVision"},
		{"For First Person Mode Only", "WeaponMenu.ForFirstPersonModeOnly"},
		{"Add To Inventory", "WeaponMenu.AddToInventory"},
		{"Saved Weapons Only", "WeaponMenu.SavedWeaponsOnly"},
		{"One Star", "WeaponMenu.OneStar"},
		{"1 Star", "RoadLawsMenu.OneStar"},
		{"2 Stars", "RoadLawsMenu.TwoStars"},
		{"3 Stars", "RoadLawsMenu.ThreeStars"},
		{"4 Stars", "RoadLawsMenu.FourStars"},
		{"5 Stars", "RoadLawsMenu.FiveStars"},
		{"Two Stars Or Less", "WeaponMenu.TwoStarsOrLess"},
		{"Three Stars Or Less", "WeaponMenu.ThreeStarsOrLess"},
		{"Four Stars Or Less", "WeaponMenu.FourStarsOrLess"},
		{"Five Stars Or Less", "WeaponMenu.FiveStarsOrLess"},
		{"Melee", "WeaponMenu.Melee"},
		{"Handguns", "WeaponMenu.Handguns"},
		{"Submachine Guns", "WeaponMenu.SubmachineGuns"},
		{"Assault Rifles", "WeaponMenu.AssaultRifles"},
		{"Shotguns", "WeaponMenu.Shotguns"},
		{"Sniper Rifles", "WeaponMenu.SniperRifles"},
		{"Heavy Weapons", "WeaponMenu.HeavyWeapons"},
		{"Thrown Weapons", "WeaponMenu.ThrownWeapons"},
		{"Army", "WeaponMenu.TintArmy"},
		{"LSPD", "WeaponMenu.TintLSPD"},
		{"Platinum", "WeaponMenu.TintPlatinum"},
		{"Calm", "WorldMenu.Calm"},
		{"Earth", "WorldMenu.Earth"},
		{"Moon", "WorldMenu.Moon"},
		{"Pluto", "WorldMenu.Pluto"},
		{"Near Zero", "WorldMenu.NearZero"},
		{"Gentle Breeze", "WorldMenu.GentleBreeze"},
		{"Strong Breeze", "WorldMenu.StrongBreeze"},
		{"Often", "WorldMenu.Often"},
		{"Very Often", "WorldMenu.VeryOften"},
		{"Base Jumps", "WorldMenu.BaseJumps"},
		{"Races", "WorldMenu.Races"},
		{"Darts", "WorldMenu.Darts"},
		{"Golf", "WorldMenu.Golf"},
		{"Hunting", "WorldMenu.Hunting"},
		{"Pilot School", "WorldMenu.PilotSchool"},
		{"Shooting Range", "WorldMenu.ShootingRange"},
		{"Tennis", "WorldMenu.Tennis"},
		{"Triathlon", "WorldMenu.Triathlon"},
		{"Yoga", "WorldMenu.Yoga"},
		{"Random Weather", "WorldMenu.RandomWeather"},
		{"Mixed Weather", "WorldMenu.MixedWeather"},
		{"Custom Order", "WorldMenu.CustomOrder"},
		{"Every 1 Min", "WorldMenu.Every1Min"},
		{"Every 3 Min", "WorldMenu.Every3Min"},
		{"Every 5 Min", "WorldMenu.Every5Min"},
		{"Every 7 Min", "WorldMenu.Every7Min"},
		{"Every 10 Min", "WorldMenu.Every10Min"},
		{"Every 15 Min", "WorldMenu.Every15Min"},
		{"Every 30 Min", "WorldMenu.Every30Min"},
		{"Primary", "PaintMenu.Primary"},
		{"Secondary", "PaintMenu.Secondary"},
		{"Primary & Secondary", "PaintMenu.PrimaryAndSecondary"},
		{"Pearlescent", "PaintMenu.Pearlescent"},
		{"Wheels", "PaintMenu.Wheels"},
		{"Interior", "PaintMenu.Interior"},
		{"Dash", "PaintMenu.Dash"},
		{"Classic", "PaintMenu.Classic"},
		{"Metallic", "PaintMenu.Metallic"},
		{"Matte", "PaintMenu.Matte"},
		{"Metals", "PaintMenu.Metals"},
		{"Util", "PaintMenu.Util"},
		{"Worn", "PaintMenu.Worn"},
		{"Chrome", "PaintMenu.Chrome"},
		{"Index", "PaintMenu.Index"},
		{"Custom", "PaintMenu.Custom"},
		{"Saved Colour Sets", "PaintMenu.SavedColourSets"},
		{"Random Colour", "PaintMenu.RandomColour"},
		{"Molotov", "PropsMenu.ExplosionMolotov"},
		{"Water Jet (Short)", "PropsMenu.ExplosionWaterJetShort"},
		{"Gas Jet (Brief)", "PropsMenu.ExplosionGasJetBrief"},
		{"Water Jet (Tall)", "PropsMenu.ExplosionWaterJetTall"},
		{"Gas Jet (Prolonged)", "PropsMenu.ExplosionGasJetProlonged"},
		{"Grenade", "PropsMenu.ExplosionGrenade"},
		{"Smoke Bomb", "PropsMenu.ExplosionSmokeBomb"},
		{"CS Gas 1", "PropsMenu.ExplosionCSGas1"},
		{"CS Gas 2", "PropsMenu.ExplosionCSGas2"},
		{"Flare", "PropsMenu.ExplosionFlare"},
		{"Mine", "PropsMenu.ExplosionMine"},
		{"Water Jet (Brief)", "PropsMenu.ExplosionWaterJetBrief"},
		{"Blimp Explosion", "PropsMenu.ExplosionBlimp"},
		{"Mini Detonation", "PropsMenu.ExplosionMiniDetonation"},
		{"Small Fireball With Radius", "PropsMenu.ExplosionSmallFireballWithRadius"},
		{"Small Fireball #1", "PropsMenu.ExplosionSmallFireball1"},
		{"Small Fireball #2", "PropsMenu.ExplosionSmallFireball2"},
		{"Small Fireball #3", "PropsMenu.ExplosionSmallFireball3"},
		{"Medium Fireball #1", "PropsMenu.ExplosionMediumFireball1"},
		{"Medium Fireball #2", "PropsMenu.ExplosionMediumFireball2"},
		{"Medium Fireball #3", "PropsMenu.ExplosionMediumFireball3"},
		{"Large Fireball #1", "PropsMenu.ExplosionLargeFireball1"},
		{"Large Fireball #2", "PropsMenu.ExplosionLargeFireball2"},
		{"Large Fireball #3", "PropsMenu.ExplosionLargeFireball3"},
		{"Large Fireball #4", "PropsMenu.ExplosionLargeFireball4"},
		{"Left", "NeonMenu.Left"},
		{"Right", "NeonMenu.Right"},
		{"Front", "NeonMenu.Front"},
		{"Back", "NeonMenu.Back"},
		{"Unknown", "NeonMenu.Unknown"},
		{"Bright White", "NeonMenu.BrightWhite"},
		{"Dim White", "NeonMenu.DimWhite"},
		{"Electric Blue", "NeonMenu.ElectricBlue"},
		{"Mint Green", "NeonMenu.MintGreen"},
		{"Lime Green", "NeonMenu.LimeGreen"},
		{"Golden Shower", "NeonMenu.GoldenShower"},
		{"Pony Pink", "NeonMenu.PonyPink"},
		{"Hot Pink", "NeonMenu.HotPink"},
		{"Blacklight", "NeonMenu.Blacklight"},
		{"Black Light", "NeonMenu.BlackLight"},
		{"Stock", "NeonMenu.Stock"},
		{"Spoiler", "VehModMenu.ModCategorySpoiler"},
		{"Front Bumper", "VehModMenu.ModCategoryFrontBumper"},
		{"Rear Bumper", "VehModMenu.ModCategoryRearBumper"},
		{"Side Skirt", "VehModMenu.ModCategorySideSkirt"},
		{"Exhaust", "VehModMenu.ModCategoryExhaust"},
		{"Frame", "VehModMenu.ModCategoryFrame"},
		{"Grille", "VehModMenu.ModCategoryGrille"},
		{"Hood", "VehModMenu.ModCategoryHood"},
		{"Fenders", "VehModMenu.ModCategoryFenders"},
		{"Left Fender", "VehModMenu.ModCategoryLeftFender"},
		{"Right Fender", "VehModMenu.ModCategoryRightFender"},
		{"Roof", "VehModMenu.ModCategoryRoof"},
		{"Engine", "VehModMenu.ModCategoryEngine"},
		{"Brakes", "VehModMenu.ModCategoryBrakes"},
		{"Transmission", "VehModMenu.ModCategoryTransmission"},
		{"Horns", "VehModMenu.ModCategoryHorns"},
		{"Suspension", "VehModMenu.ModCategorySuspension"},
		{"Armor", "VehModMenu.ModCategoryArmor"},
		{"Plate Holder", "VehModMenu.ModCategoryPlateHolder"},
		{"Vanity Plates", "VehModMenu.ModCategoryVanityPlates"},
		{"Trim Design", "VehModMenu.ModCategoryTrimDesign"},
		{"Ornaments", "VehModMenu.ModCategoryOrnaments"},
		{"Dashboard", "VehModMenu.ModCategoryDashboard"},
		{"Dial Design", "VehModMenu.ModCategoryDialDesign"},
		{"Door Speakers", "VehModMenu.ModCategoryDoorSpeakers"},
		{"Seats", "VehModMenu.ModCategorySeats"},
		{"Steering Wheel", "VehModMenu.ModCategorySteeringWheel"},
		{"Shifter Levers", "VehModMenu.ModCategoryShifterLevers"},
		{"Plaques", "VehModMenu.ModCategoryPlaques"},
		{"Speakers", "VehModMenu.ModCategorySpeakers"},
		{"Trunk", "VehModMenu.ModCategoryTrunk"},
		{"Hydraulics", "VehModMenu.ModCategoryHydraulics"},
		{"Engine Block", "VehModMenu.ModCategoryEngineBlock"},
		{"Air Filter", "VehModMenu.ModCategoryAirFilter"},
		{"Struts", "VehModMenu.ModCategoryStruts"},
		{"Arch Cover", "VehModMenu.ModCategoryArchCover"},
		{"Aerials", "VehModMenu.ModCategoryAerials"},
		{"Trim", "VehModMenu.ModCategoryTrim"},
		{"Tank", "VehModMenu.ModCategoryTank"},
		{"Windows", "VehModMenu.ModCategoryWindows"},
		{"Livery", "VehModMenu.ModCategoryLivery"},
		{"Turbo", "VehModMenu.ModCategoryTurbo"},
		{"Xenon Headlights", "VehModMenu.ModCategoryXenonHeadlights"},
		{"Bulletproof Tires", "VehModMenu.ModCategoryBulletproofTyres"},
		{"Custom Tires", "VehModMenu.ModCategoryCustomTyres"},
		{"Wheel Category", "VehModMenu.WheelCategory"},
		{"Wheel Choice", "VehModMenu.WheelChoice"},
		{"Engine Sound", "VehModMenu.EngineSound"},
		{"Xenon Lights Colour", "VehModMenu.XenonLightsColour"},
		{"Sport", "VehModMenu.WheelSport"},
		{"Muscle", "VehModMenu.WheelMuscle"},
		{"Lowrider", "VehModMenu.WheelLowrider"},
		{"SUV", "VehModMenu.WheelSUV"},
		{"Offroad", "VehModMenu.WheelOffroad"},
		{"Tuner", "VehModMenu.WheelTuner"},
		{"Bike", "VehModMenu.WheelBike"},
		{"High-End", "VehModMenu.WheelHighEnd"},
		{"Benny's Originals", "VehModMenu.WheelBennysOriginals"},
		{"Benny's Bespoke", "VehModMenu.WheelBennysBespoke"},
		{"Formula", "VehModMenu.WheelFormula"},
		{"Street", "VehModMenu.WheelStreet"},
		{"Track", "VehModMenu.WheelTrack"},
		{"Classical Horn Loop 1 Preview", "VehModMenu.HornClassicalLoop1Preview"},
		{"Classical Horn 8 Preview", "VehModMenu.HornClassical8Preview"},
		{"Classical Horn Loop 2 Preview", "VehModMenu.HornClassicalLoop2Preview"},
		{"Halloween Loop 1 Preview", "VehModMenu.HornHalloweenLoop1Preview"},
		{"Halloween Loop 2 Preview", "VehModMenu.HornHalloweenLoop2Preview"},
		{"San Andreas Loop Preview", "VehModMenu.HornSanAndreasLoopPreview"},
		{"Liberty City Loop Preview", "VehModMenu.HornLibertyCityLoopPreview"},
		{"Festive Bells 1", "VehModMenu.HornFestiveBells1"},
		{"Festive Bells 2", "VehModMenu.HornFestiveBells2"},
		{"Festive Bells 3", "VehModMenu.HornFestiveBells3"},
		{"Unknown Horn", "VehModMenu.UnknownHorn"},
		{"Blue on White", "VehModMenu.PlateBlueOnWhite"},
		{"Yellow/Black", "VehModMenu.PlateYellowBlack"},
		{"Gold/Blue", "VehModMenu.PlateGoldBlue"},
		{"Blue/White SA Caps", "VehModMenu.PlateBlueWhiteSACaps"},
		{"Blue/White SA Exempt", "VehModMenu.PlateBlueWhiteSAExempt"},
		{"Blue/White Yankton", "VehModMenu.PlateBlueWhiteYankton"},
		{"Sun", "TimeMenu.DaySun"},
		{"Mon", "TimeMenu.DayMon"},
		{"Tue", "TimeMenu.DayTue"},
		{"Wed", "TimeMenu.DayWed"},
		{"Thu", "TimeMenu.DayThu"},
		{"Fri", "TimeMenu.DayFri"},
		{"Sat", "TimeMenu.DaySat"},
		{"Minimum", "TimeMenu.MinimumSpeed"},
		{"Frozen Time (0s/s)", "TimeMenu.FlowRateFrozen"},
		{"Half a Second per Second", "TimeMenu.FlowRateHalfSecond"},
		{"Real Time (1s/s)", "TimeMenu.FlowRateRealTime"},
		{"2 Seconds per Second", "TimeMenu.FlowRate2Seconds"},
		{"3 Seconds per Second", "TimeMenu.FlowRate3Seconds"},
		{"5 Seconds per Second", "TimeMenu.FlowRate5Seconds"},
		{"6 Seconds per Second", "TimeMenu.FlowRate6Seconds"},
		{"10 Seconds per Second", "TimeMenu.FlowRate10Seconds"},
		{"12 Seconds per Second", "TimeMenu.FlowRate12Seconds"},
		{"15 Seconds per Second", "TimeMenu.FlowRate15Seconds"},
		{"Normal Time (30s/s)", "TimeMenu.FlowRateNormal"},
		{"1 Minute per Second", "TimeMenu.FlowRate1Minute"},
		{"2 Minutes per Second", "TimeMenu.FlowRate2Minutes"},
		{"3 Minutes per Second", "TimeMenu.FlowRate3Minutes"},
		{"5 Minutes per Second", "TimeMenu.FlowRate5Minutes"},
		{"6 Minutes per Second", "TimeMenu.FlowRate6Minutes"},
		{"10 Minutes per Second", "TimeMenu.FlowRate10Minutes"},
		{"12 Minutes per Second", "TimeMenu.FlowRate12Minutes"},
		{"15 Minutes per Second", "TimeMenu.FlowRate15Minutes"},
		{"30 Minutes per Second", "TimeMenu.FlowRate30Minutes"},
		{"1 Hour per Second", "TimeMenu.FlowRate1Hour"},
		{"3 Hours per Second", "TimeMenu.FlowRate3Hours"},
		{"6 Hours per Second", "TimeMenu.FlowRate6Hours"},
		{"12 Hours per Second", "TimeMenu.FlowRate12Hours"},
		{"1 Day per Second", "TimeMenu.FlowRate1Day"},
		{"IsFreeAiming", "AimbotMenu.IsFreeAiming"},
		{"Nearest Crosshair", "AimbotMenu.NearestCrosshair"},
		{"Title Text", "MiscMenu.MenuColorTitleText"},
		{"Title Box", "MiscMenu.MenuColorTitleBox"},
		{"Item Text", "MiscMenu.MenuColorItemText"},
		{"Item Box", "MiscMenu.MenuColorItemBox"},
		{"Active Item Text", "MiscMenu.MenuColorActiveItemText"},
		{"Active Item Box", "MiscMenu.MenuColorActiveItemBox"},
		{"Locked List Item", "MiscMenu.MenuColorLockedListItem"},
		{"Unlocked List Item", "MiscMenu.MenuColorUnlockedListItem"},
		{"Filled Wanted Star", "MiscMenu.MenuColorFilledWantedStar"},
		{"Empty Wanted Star", "MiscMenu.MenuColorEmptyWantedStar"},
		{"Symbol When Sub-Menu Exists", "MiscMenu.MenuColorSymbolWhenSubMenuExists"},
		{"Preview Image Borders", "MiscMenu.MenuColorPreviewImageBorders"},
		{"Alpha (Opacity)", "MiscMenu.AlphaOpacity"},
		{"White", "Common.ColorWhite"},
		{"Black", "Common.ColorBlack"},
		{"Red", "Common.ColorRed"},
		{"Green", "Common.ColorGreen"},
		{"Blue", "Common.ColorBlue"},
		{"Orange", "Common.ColorOrange"},
		{"Purple", "Common.ColorPurple"},
		{"Grey", "Common.ColorGrey"},
		{"Brown", "Common.ColorBrown"},
		{"Pink", "Common.ColorPink"},
		{"Yellow", "Common.ColorYellow"},
		{"Gold", "Common.ColorGold"},
		{"Dark Green", "Common.ColorDarkGreen"},
		{"Dark Purple", "Common.ColorDarkPurple"},
		{"Dark Blue", "Common.ColorDarkBlue"},
		{"Choose Neon Lights Color", "NeonMenu.ChooseNeonLightsColor"},
		{"Vehicle Control Options", "VehicleMenu.VehicleControlOptions"},
		{"Object Placement", "PropsMenu.ObjectPlacement"},
		{"Enter Name Manually", "PaintMenu.EnterNameManually"},
		{"Slow", "Common.Slow"},
		{"Fast", "Common.Fast"},
		{"Very Slow", "Common.VerySlow"},
		{"Very Fast", "Common.VeryFast"},
		{"Default Controller Input:", "Common.DefaultControllerInput"},
		{"Default Airbrake Keys (change in XML):", "AirbrakeHelp.DefaultAirbrakeKeys"},
		{"Q/Z - Move Up/Down", "AirbrakeHelp.MoveUpDown"},
		{"A/D - Rotate Left/Right", "AirbrakeHelp.RotateLeftRight"},
		{"W/S - Move Forward/Back", "AirbrakeHelp.MoveForwardBack"},
		{"Space + A/D - Move Left/Right", "AirbrakeHelp.SpaceADMoveLeftRight"},
		{"Shift - Toggle Move Speed", "AirbrakeHelp.ShiftToggleMoveSpeed"},
		{"T - Toggle Frozen Time", "AirbrakeHelp.TToggleFrozenTime"},
		{"H - Toggle This Help", "AirbrakeHelp.HToggleThisHelp"},
		{"Triggers - Move Up/Down", "AirbrakeHelp.TriggersMoveUpDown"},
		{"Left/Right Bumper - Rotate", "AirbrakeHelp.LeftRightBumperRotate"},
		{"A - Toggle Move Speed", "AirbrakeHelp.AToggleMoveSpeed"},
		{"B - Toggle Frozen Time", "AirbrakeHelp.BToggleFrozenTime"},
		{"Mouse / Camera Controls (change in XML):", "AirbrakeHelp.MouseCameraControls"},
		{"M - Toggle Mouse Control ON/OFF", "AirbrakeHelp.MToggleMouseControl"},
		{"Default Object Placement Keys (change in XML):", "PropPlacementHelp.DefaultObjectPlacementKeys"},
		{"A/D - Rotate Left/Right (Alt: Roll)", "PropPlacementHelp.RotateLeftRightAltRoll"},
		{"W/S - Move Forward/Back (Alt: Pitch)", "PropPlacementHelp.MoveForwardBackAltPitch"},
		{"Alt - Alternate Movement", "PropPlacementHelp.AltAlternateMovement"},
		{"[ and ] - Decrease/Increase Move Speed", "PropPlacementHelp.BracketsChangeMoveSpeed"},
		{"G - Toggle Object Frozen On Exit", "PropPlacementHelp.GToggleObjectFrozenOnExit"},
		{"A - Cycle Move Speeds", "PropPlacementHelp.ACycleMoveSpeeds"},
		{"Y - Toggle Object Frozen On Exit", "PropPlacementHelp.YToggleObjectFrozenOnExit"},
		{"Press 'Menu Back' to save and exit this mode", "PropPlacementHelp.PressMenuBackToSaveAndExit"},
		{"January", "TimeMenu.MonthJanuary"},
		{"February", "TimeMenu.MonthFebruary"},
		{"March", "TimeMenu.MonthMarch"},
		{"April", "TimeMenu.MonthApril"},
		{"May", "TimeMenu.MonthMay"},
		{"June", "TimeMenu.MonthJune"},
		{"July", "TimeMenu.MonthJuly"},
		{"August", "TimeMenu.MonthAugust"},
		{"September", "TimeMenu.MonthSeptember"},
		{"October", "TimeMenu.MonthOctober"},
		{"November", "TimeMenu.MonthNovember"},
		{"December", "TimeMenu.MonthDecember"},
		{"Sunday", "TimeMenu.WeekSunday"},
		{"Monday", "TimeMenu.WeekMonday"},
		{"Tuesday", "TimeMenu.WeekTuesday"},
		{"Wednesday", "TimeMenu.WeekWednesday"},
		{"Thursday", "TimeMenu.WeekThursday"},
		{"Friday", "TimeMenu.WeekFriday"},
		{"Saturday", "TimeMenu.WeekSaturday"},
		{"NORTH", "TeleportMenu.CompassNorth"},
		{"NORTH WEST", "TeleportMenu.CompassNorthWest"},
		{"WEST", "TeleportMenu.CompassWest"},
		{"SOUTH WEST", "TeleportMenu.CompassSouthWest"},
		{"SOUTH", "TeleportMenu.CompassSouth"},
		{"SOUTH EAST", "TeleportMenu.CompassSouthEast"},
		{"EAST", "TeleportMenu.CompassEast"},
		{"NORTH EAST", "TeleportMenu.CompassNorthEast"},
		{"\\\"WEAPON_UNARMED\\\"", "WeaponMenu.WeaponUnarmed"},
		{"\\\"WEAPON_NIGHTSTICK\\\"", "WeaponMenu.WeaponNightstick"},
		{"\\\"WEAPON_FLASHLIGHT\\\"", "WeaponMenu.WeaponFlashlight"},
		{"\\\"WEAPON_KNIFE\\\"", "WeaponMenu.WeaponKnife"},
		{"\\\"WEAPON_DAGGER\\\"", "WeaponMenu.WeaponDagger"},
		{"\\\"WEAPON_HAMMER\\\"", "WeaponMenu.WeaponHammer"},
		{"\\\"WEAPON_BAT\\\"", "WeaponMenu.WeaponBat"},
		{"\\\"WEAPON_GOLFCLUB\\\"", "WeaponMenu.WeaponGolfclub"},
		{"\\\"WEAPON_CROWBAR\\\"", "WeaponMenu.WeaponCrowbar"},
		{"\\\"WEAPON_POOLCUE\\\"", "WeaponMenu.WeaponPoolcue"},
		{"\\\"WEAPON_WRENCH\\\"", "WeaponMenu.WeaponWrench"},
		{"\\\"WEAPON_MACHETE\\\"", "WeaponMenu.WeaponMachete"},
		{"\\\"WEAPON_BOTTLE\\\"", "WeaponMenu.WeaponBottle"},
		{"\\\"WEAPON_PISTOL\\\"", "WeaponMenu.WeaponPistol"},
		{"\\\"WEAPON_APPISTOL\\\"", "WeaponMenu.WeaponAppistol"},
		{"\\\"WEAPON_REVOLVER\\\"", "WeaponMenu.WeaponRevolver"},
		{"\\\"WEAPON_STUNGUN\\\"", "WeaponMenu.WeaponStungun"},
		{"\\\"WEAPON_FLAREGUN\\\"", "WeaponMenu.WeaponFlaregun"},
		{"\\\"WEAPON_MACHINEPISTOL\\\"", "WeaponMenu.WeaponMachinepistol"},
		{"\\\"WEAPON_MARKSMANPISTOL\\\"", "WeaponMenu.WeaponMarksmanspistol"},
		{"\\\"WEAPON_MINISMG\\\"", "WeaponMenu.WeaponMinismg"},
		{"\\\"WEAPON_ASSAULTSMG\\\"", "WeaponMenu.WeaponAssaultsmg"},
		{"\\\"WEAPON_ASSAULTRIFLE\\\"", "WeaponMenu.WeaponAssaultrifle"},
		{"\\\"WEAPON_CARBINERIFLE\\\"", "WeaponMenu.WeaponCarbinerifle"},
		{"\\\"WEAPON_ADVANCEDRIFLE\\\"", "WeaponMenu.WeaponAdvancedrifle"},
		{"\\\"WEAPON_COMPACTRIFLE\\\"", "WeaponMenu.WeaponCompactrifle"},
		{"\\\"WEAPON_HEAVYSHOTGUN\\\"", "WeaponMenu.WeaponHeavyshotgun"},
		{"\\\"WEAPON_DBSHOTGUN\\\"", "WeaponMenu.WeaponDbshotgun"},
		{"\\\"WEAPON_AUTOSHOTGUN\\\"", "WeaponMenu.WeaponAutoshotgun"},
		{"\\\"WEAPON_MUSKET\\\"", "WeaponMenu.WeaponMusket"},
		{"\\\"WEAPON_SAWNOFFSHOTGUN\\\"", "WeaponMenu.WeaponSawnoffshotgun"},
		{"\\\"WEAPON_COMBATMG\\\"", "WeaponMenu.WeaponCombatmg"},
		{"\\\"WEAPON_MINIGUN\\\"", "WeaponMenu.WeaponMinigun"},
		{"\\\"WEAPON_GUSENBERG\\\"", "WeaponMenu.WeaponGusenberg"},
		{"\\\"WEAPON_SNIPERRIFLE\\\"", "WeaponMenu.WeaponSniperrifle"},
		{"\\\"WEAPON_HEAVYSNIPER\\\"", "WeaponMenu.WeaponHeavysniper"},
		{"\\\"WEAPON_GRENADELAUNCHER\\\"", "WeaponMenu.WeaponGrenadelauncher"},
		{"\\\"WEAPON_GRENADELAUNCHER_SMOKE\\\"", "WeaponMenu.WeaponGrenadelauncherSmoke"},
		{"\\\"WEAPON_RPG\\\"", "WeaponMenu.WeaponRpg"},
		{"\\\"WEAPON_HOMINGLAUNCHER\\\"", "WeaponMenu.WeaponHominglauncher"},
		{"\\\"WEAPON_COMPACTLAUNCHER\\\"", "WeaponMenu.WeaponCompactlauncher"},
		{"\\\"WEAPON_RAILGUN\\\"", "WeaponMenu.WeaponRailgun"},
		{"\\\"WEAPON_FIREWORK\\\"", "WeaponMenu.WeaponFirework"},
		{"\\\"WEAPON_RAYPISTOL\\\"", "WeaponMenu.WeaponRaypistol"},
		{"\\\"WEAPON_RAYCARBINE\\\"", "WeaponMenu.WeaponRaycarbine"},
		{"\\\"WEAPON_RAYMINIGUN\\\"", "WeaponMenu.WeaponRayminigun"},
		{"\\\"WEAPON_GRENADE\\\"", "WeaponMenu.WeaponGrenade"},
		{"\\\"WEAPON_MOLOTOV\\\"", "WeaponMenu.WeaponMolotov"},
		{"\\\"VEHICLE_WEAPON_PLAYER_BULLET\\\"", "WeaponMenu.VehicleWeaponPlayerBullet"},
		{"\\\"VEHICLE_WEAPON_PLAYER_LAZER\\\"", "WeaponMenu.VehicleWeaponPlayerLazer"},
		{"\\\"VEHICLE_WEAPON_MINE\\\"", "WeaponMenu.VehicleWeaponMine"},
		{"\\\"VEHICLE_WEAPON_MINE_KINETIC\\\"", "WeaponMenu.VehicleWeaponMineKinetic"},
		{"\\\"VEHICLE_WEAPON_MINE_EMP\\\"", "WeaponMenu.VehicleWeaponMineEmp"},
		{"\\\"VEHICLE_WEAPON_MINE_SPIKE\\\"", "WeaponMenu.VehicleWeaponMineSpike"},
		{"\\\"VEHICLE_WEAPON_MINE_SLICK\\\"", "WeaponMenu.VehicleWeaponMineSlick"},
		{"\\\"VEHICLE_WEAPON_MINE_TAR\\\"", "WeaponMenu.VehicleWeaponMineTar"},
		{"\\\"WEAPON_PROXMINE\\\"", "WeaponMenu.WeaponProxmine"},
		{"Mayhem", "VehicleMenu.Mayhem"},
		{"Bottom Right", "Common.BottomRight"},
		{"Bottom Center", "Common.BottomCenter"},
		{"Top Right", "Common.TopRight"},
		{"Classic Black", "WeaponMenu.TintMK2ClassicBlack"},
		{"Classic Gray", "WeaponMenu.TintMK2ClassicGray"},
		{"Classic Two-Tone", "WeaponMenu.TintMK2ClassicTwoTone"},
		{"Classic White", "WeaponMenu.TintMK2ClassicWhite"},
		{"Classic Beige", "WeaponMenu.TintMK2ClassicBeige"},
		{"Classic Green", "WeaponMenu.TintMK2ClassicGreen"},
		{"Classic Blue", "WeaponMenu.TintMK2ClassicBlue"},
		{"Classic Earth", "WeaponMenu.TintMK2ClassicEarth"},
		{"Classic Brown & Black", "WeaponMenu.TintMK2ClassicBrownBlack"},
		{"Red Contrast", "WeaponMenu.TintMK2RedContrast"},
		{"Blue Contrast", "WeaponMenu.TintMK2BlueContrast"},
		{"Yellow Contrast", "WeaponMenu.TintMK2YellowContrast"},
		{"Orange Contrast", "WeaponMenu.TintMK2OrangeContrast"},
		{"Bold Pink", "WeaponMenu.TintMK2BoldPink"},
		{"Bold Purple & Yellow", "WeaponMenu.TintMK2BoldPurpleYellow"},
		{"Bold Orange", "WeaponMenu.TintMK2BoldOrange"},
		{"Bold Green & Purple", "WeaponMenu.TintMK2BoldGreenPurple"},
		{"Bold Red Features", "WeaponMenu.TintMK2BoldRedFeatures"},
		{"Bold Green Features", "WeaponMenu.TintMK2BoldGreenFeatures"},
		{"Bold Cyan Features", "WeaponMenu.TintMK2BoldCyanFeatures"},
		{"Bold Yellow Features", "WeaponMenu.TintMK2BoldYellowFeatures"},
		{"Bold Red & White", "WeaponMenu.TintMK2BoldRedWhite"},
		{"Bold Blue & White", "WeaponMenu.TintMK2BoldBlueWhite"},
		{"Metallic Gold", "WeaponMenu.TintMK2MetallicGold"},
		{"Metallic Platinum", "WeaponMenu.TintMK2MetallicPlatinum"},
		{"Metallic Gray & Lilca", "WeaponMenu.TintMK2MetallicGrayLilca"},
		{"Metallic Purple & Lime", "WeaponMenu.TintMK2MetallicPurpleLime"},
		{"Metallic Red", "WeaponMenu.TintMK2MetallicRed"},
		{"Metallic Green", "WeaponMenu.TintMK2MetallicGreen"},
		{"Metallic Blue", "WeaponMenu.TintMK2MetallicBlue"},
		{"Metallic White & Aqua", "WeaponMenu.TintMK2MetallicWhiteAqua"},
		{"Metallic Red & Yellow", "WeaponMenu.TintMK2MetallicRedYellow"},
		{"NPCs", "AimbotMenu.NPCs"},
		{"Pelvis", "AimbotMenu.Pelvis"},
		{"Neck", "AimbotMenu.Neck"},
		{"Head", "AimbotMenu.Head"},
		{"Careless Driver", "TeleportMenu.CarelessDriver"},
		{"Careful Driver", "TeleportMenu.CarefulDriver"},
		{"Prioritise Shortcuts", "TeleportMenu.PrioritiseShortcuts"},
		{"Straight To Target", "TeleportMenu.StraightToTarget"},
		{"Zero", "WeaponMenu.Zero"},
		{"Tiny", "WeaponMenu.Tiny"},
		{"Some", "WeaponMenu.Some"},
		{"50/50", "WeaponMenu.FiftyFifty"},
		{"Good", "WeaponMenu.Good"},
		{"Great", "WeaponMenu.Great"},
		{"Died At 2 Stars Or More", "MainMenu.PrisonDiedAt2StarsOrMore"},
		{"Died At 3 Stars Or More", "MainMenu.PrisonDiedAt3StarsOrMore"},
		{"Died At 4 Stars Or More", "MainMenu.PrisonDiedAt4StarsOrMore"},
		{"Died At 5 Stars", "MainMenu.PrisonDiedAt5Stars"},
		{"UNLIMITED", "MainMenu.PrisonDischargeUnlimited"},
		{"10 MIN", "MainMenu.PrisonDischarge10Min"},
		{"20 MIN", "MainMenu.PrisonDischarge20Min"},
		{"30 MIN", "MainMenu.PrisonDischarge30Min"},
		{"60 MIN", "MainMenu.PrisonDischarge60Min"},
		{"90 MIN", "MainMenu.PrisonDischarge90Min"},
		{"120 MIN", "MainMenu.PrisonDischarge120Min"},
		{"No Waves", "WorldMenu.NoWaves"},
		{"Freeze Waves", "WorldMenu.FreezeWaves"},
		{"Map", "MiscMenu.PauseTabMap"},
		{"Brief", "MiscMenu.PauseTabBrief"},
		{"Friends", "MiscMenu.PauseTabFriends"},
		{"Gallery", "MiscMenu.PauseTabGallery"},
		{"Game", "MiscMenu.PauseTabGame"},
		{"Settings", "MiscMenu.PauseTabSettings"},
		{"Stats", "MiscMenu.PauseTabStats"},
		{"Store", "MiscMenu.PauseTabStore"},
		{"Online", "MiscMenu.PauseTabOnline"},
		{"No Function", "HotkeysMenu.NoFunction"},
		{"Fix Car", "HotkeysMenu.FixCar"},
		{"Clean Car", "HotkeysMenu.CleanCar"},
		{"Heal Player", "HotkeysMenu.HealPlayer"},
		{"Reset Wanted", "HotkeysMenu.ResetWanted"},
		{"Replay Last Anim", "HotkeysMenu.ReplayLastAnim"},
		{"Teleport To Marker", "HotkeysMenu.TeleportToMarker"},
		{"Teleport To Mission Marker", "HotkeysMenu.TeleportToMissionMarker"},
		{"Teleport To Vehicle As Passenger", "HotkeysMenu.TeleportToVehicleAsPassenger"},
		{"Teleport To Last Veh", "HotkeysMenu.TeleportToLastVehicle"},
		{"Toggle Invisibility", "HotkeysMenu.ToggleInvisibility"},
		{"Fill Ammo", "HotkeysMenu.FillAmmo"},
		{"Next Radio Track", "HotkeysMenu.NextRadioTrack"},
		{"Toggle Night Vision", "HotkeysMenu.ToggleNightVision"},
		{"Toggle Thermal Vision", "HotkeysMenu.ToggleThermalVision"},
		{"Slow Motion (Hold Key)", "HotkeysMenu.SlowMotionHoldKey"},
		{"Half Normal Motion (Hold Key)", "HotkeysMenu.HalfNormalMotionHoldKey"},
		{"Normal Motion (Hold Key)", "HotkeysMenu.NormalMotionHoldKey"},
		{"Vehicle Extra Power (Hold Key)", "HotkeysMenu.VehicleExtraPowerHoldKey"},
		{"Kill All Nearby Peds", "HotkeysMenu.KillAllNearbyPeds"},
		{"Explode All Vehicles", "HotkeysMenu.ExplodeAllVehicles"},
		{"Flip A Vehicle", "HotkeysMenu.FlipAVehicle"},
		{"Speed Limiter", "HotkeysMenu.SpeedLimiter"},
		{"Toggle Invincibility", "HotkeysMenu.ToggleInvincibility"},
		{"Toggle Engine ON/OFF", "HotkeysMenu.ToggleEngineOnOff"},
		{"Kill Engine", "HotkeysMenu.KillEngine"},
		{"Driver Window Roll", "HotkeysMenu.DriverWindowRoll"},
		{"Interior Light", "HotkeysMenu.InteriorLight"},
		{"Search Light", "HotkeysMenu.SearchLight"},
		{"Give All Weapons", "HotkeysMenu.GiveAllWeapons"},
		{"Toggle Vision For Sniper Rifles", "HotkeysMenu.ToggleVisionForSniperRifles"},
		{"Doors Locked", "HotkeysMenu.DoorsLocked"},
		{"Change Seat", "HotkeysMenu.ChangeSeat"},
		{"Toggle Global Game Speed", "HotkeysMenu.ToggleGlobalGameSpeed"},
		{"Toggle Handbrake", "HotkeysMenu.ToggleHandbrake"},
		{"Toggle Burnout", "HotkeysMenu.ToggleBurnout"},
		{"Toggle Vehicle Alarm", "HotkeysMenu.ToggleVehicleAlarm"},
		{"Toggle Traction Control", "HotkeysMenu.ToggleTractionControl"},
		{"Remove Waypoint Marker", "HotkeysMenu.RemoveWaypointMarker"},
		{"Clear Props", "HotkeysMenu.ClearProps"},
		{"Enter Damaged Vehicle", "HotkeysMenu.EnterDamagedVehicle"},
		{"Fire Mode", "HotkeysMenu.FireMode"},
		{"Mini Map Size", "HotkeysMenu.MiniMapSize"},
		{"Spawn Bodyguard", "HotkeysMenu.SpawnBodyguard"},
		{"Add Nearest Ped As Bodyguard", "HotkeysMenu.AddNearestPedAsBodyguard"},
		{"Dismiss All Bodyguards", "HotkeysMenu.DismissAllBodyguards"},
		{"Muffled Radio", "HotkeysMenu.MuffledRadio"},
		{"Nitrous (Hold Key)", "HotkeysMenu.NitrousHoldKey"},
		{"Drop Bomb", "HotkeysMenu.DropBomb"},
		{"Police Lights", "HotkeysMenu.PoliceLights"},
		{"Add/Remove Bodyguard Weapons", "HotkeysMenu.AddRemoveBodyguardWeapons"},
		{"Spawn Saved Vehicle", "HotkeysMenu.SpawnSavedVehicle"},
		{"Spawn Vehicle Manually", "HotkeysMenu.SpawnVehicleManually"},
		{"Drop Mine [HK + 1-6]", "HotkeysMenu.DropMineHK"},
		{"Open/Close Vehicle Door [HK + 1-6]", "HotkeysMenu.OpenCloseVehicleDoorHK"},
		{"Freeze/Unfreeze Time", "HotkeysMenu.FreezeUnfreezeTime"},
		{"Wanted Level [HK + 0-5]", "HotkeysMenu.WantedLevelHK"},
		{"Freeze/Unfreeze Wanted Level", "HotkeysMenu.FreezeUnfreezeWantedLevel"},
		{"Hide/Show HUD", "HotkeysMenu.HideShowHUD"},
		{"Traffic On/Off", "HotkeysMenu.TrafficOnOff"},
		{"MP Female", "SkinsMenu.MPFemale"},
		{"MP Male", "SkinsMenu.MPMale"},
		{"Boar", "SkinsMenu.AnimalBoar"},
		{"Cat", "SkinsMenu.AnimalCat"},
		{"Chimp", "SkinsMenu.AnimalChimp"},
		{"Chimp 2", "SkinsMenu.AnimalChimp2"},
		{"Cormorant", "SkinsMenu.AnimalCormorant"},
		{"Cow", "SkinsMenu.AnimalCow"},
		{"Coyote", "SkinsMenu.AnimalCoyote"},
		{"Crow", "SkinsMenu.AnimalCrow"},
		{"Deer", "SkinsMenu.AnimalDeer"},
		{"Dolphin", "SkinsMenu.AnimalDolphin"},
		{"Fish", "SkinsMenu.AnimalFish"},
		{"Grey Whale", "SkinsMenu.AnimalGreyWhale"},
		{"Hammerhead Shark", "SkinsMenu.AnimalHammerheadShark"},
		{"Hawk", "SkinsMenu.AnimalHawk"},
		{"Hen", "SkinsMenu.AnimalHen"},
		{"Humpback", "SkinsMenu.AnimalHumpback"},
		{"Killer Whale", "SkinsMenu.AnimalKillerWhale"},
		{"Pig", "SkinsMenu.AnimalPig"},
		{"Pigeon", "SkinsMenu.AnimalPigeon"},
		{"Poodle", "SkinsMenu.AnimalPoodle"},
		{"Pug", "SkinsMenu.AnimalPug"},
		{"Rabbit", "SkinsMenu.AnimalRabbit"},
		{"Rabbit 2", "SkinsMenu.AnimalRabbit2"},
		{"Rat", "SkinsMenu.AnimalRat"},
		{"Rhesus", "SkinsMenu.AnimalRhesus"},
		{"Rottweiler", "SkinsMenu.AnimalRottweiler"},
		{"Seagull", "SkinsMenu.AnimalSeagull"},
		{"Stingray", "SkinsMenu.AnimalStingray"},
		{"Tiger Shark", "SkinsMenu.AnimalTigerShark"},
		{"Westy", "SkinsMenu.AnimalWesty"},
		{"Custom Weapon", "WeaponMenu.CustomWeapon"},
		{"Gangsta", "WeaponMenu.Gangsta"},
		{"Countryside", "WeaponMenu.Countryside"},
		{"Random (all weapons)", "WeaponMenu.RandomAllWeapons"},
		{"Random (w/o instant kill weapons)", "WeaponMenu.RandomNoInstantKillWeapons"},
		{"African American Male", "SkinsMenu.ModelAfricanAmericanMale"},
		{"Agent", "SkinsMenu.ModelAgent"},
		{"Air Hostess", "SkinsMenu.ModelAirHostess"},
		{"Air Worker Male", "SkinsMenu.ModelAirWorkerMale"},
		{"Altruist Cult Mid-Age Male", "SkinsMenu.ModelAltruistCultMidAgeMale"},
		{"Altruist Cult Old Male", "SkinsMenu.ModelAltruistCultOldMale"},
		{"Altruist Cult Old Male 2", "SkinsMenu.ModelAltruistCultOldMale2"},
		{"Altruist Cult Young Male", "SkinsMenu.ModelAltruistCultYoungMale"},
		{"Altruist Cult Young Male 2", "SkinsMenu.ModelAltruistCultYoungMale2"},
		{"Ammu-Nation City Clerk", "SkinsMenu.ModelAmmuNationCityClerk"},
		{"Ammu-Nation Rural Clerk", "SkinsMenu.ModelAmmuNationRuralClerk"},
		{"Armenian Boss", "SkinsMenu.ModelArmenianBoss"},
		{"Armenian Goon", "SkinsMenu.ModelArmenianGoon"},
		{"Armenian Goon 2", "SkinsMenu.ModelArmenianGoon2"},
		{"Armenian Lieutenant", "SkinsMenu.ModelArmenianLieutenant"},
		{"Armoured Van Security", "SkinsMenu.ModelArmouredVanSecurity"},
		{"Armoured Van Security 2", "SkinsMenu.ModelArmouredVanSecurity2"},
		{"Army Mechanic", "SkinsMenu.ModelArmyMechanic"},
		{"Autopsy Tech", "SkinsMenu.ModelAutopsyTech"},
		{"Autoshop Worker", "SkinsMenu.ModelAutoshopWorker"},
		{"Autoshop Worker 2", "SkinsMenu.ModelAutoshopWorker2"},
		{"Autoshop Worker 3", "SkinsMenu.ModelAutoshopWorker3"},
		{"Ballas East Male", "SkinsMenu.ModelBallasEastMale"},
		{"Ballas Female", "SkinsMenu.ModelBallasFemale"},
		{"Ballas Original Male", "SkinsMenu.ModelBallasOriginalMale"},
		{"Ballas South Male", "SkinsMenu.ModelBallasSouthMale"},
		{"Bank Manager", "SkinsMenu.ModelBankManager"},
		{"Barber Female", "SkinsMenu.ModelBarberFemale"},
		{"Barman", "SkinsMenu.ModelBarman"},
		{"Bartender", "SkinsMenu.ModelBartender"},
		{"Bartender (Rural)", "SkinsMenu.ModelBartenderRural"},
		{"Baywatch Female", "SkinsMenu.ModelBaywatchFemale"},
		{"Baywatch Male", "SkinsMenu.ModelBaywatchMale"},
		{"Beach Female", "SkinsMenu.ModelBeachFemale"},
		{"Beach Male", "SkinsMenu.ModelBeachMale"},
		{"Beach Male 2", "SkinsMenu.ModelBeachMale2"},
		{"Beach Muscle Male", "SkinsMenu.ModelBeachMuscleMale"},
		{"Beach Muscle Male 2", "SkinsMenu.ModelBeachMuscleMale2"},
		{"Beach Old Male", "SkinsMenu.ModelBeachOldMale"},
		{"Beach Tramp Female", "SkinsMenu.ModelBeachTrampFemale"},
		{"Beach Tramp Male", "SkinsMenu.ModelBeachTrampMale"},
		{"Beach Young Female", "SkinsMenu.ModelBeachYoungFemale"},
		{"Beach Young Male", "SkinsMenu.ModelBeachYoungMale"},
		{"Beach Young Male 2", "SkinsMenu.ModelBeachYoungMale2"},
		{"Beach Young Male 3", "SkinsMenu.ModelBeachYoungMale3"},
		{"Bike Hire Guy", "SkinsMenu.ModelBikeHireGuy"},
		{"Biker Chic Female", "SkinsMenu.ModelBikerChicFemale"},
		{"Black Ops Soldier", "SkinsMenu.ModelBlackOpsSoldier"},
		{"Black Ops Soldier 2", "SkinsMenu.ModelBlackOpsSoldier2"},
		{"Black Street Male", "SkinsMenu.ModelBlackStreetMale"},
		{"Black Street Male 2", "SkinsMenu.ModelBlackStreetMale2"},
		{"Bodybuilder Female", "SkinsMenu.ModelBodybuilderFemale"},
		{"Bouncer", "SkinsMenu.ModelBouncer"},
		{"Breakdancer Male", "SkinsMenu.ModelBreakdancerMale"},
		{"Bride", "SkinsMenu.ModelBride"},
		{"Burger Drug Worker", "SkinsMenu.ModelBurgerDrugWorker"},
		{"Busboy", "SkinsMenu.ModelBusboy"},
		{"Business Casual", "SkinsMenu.ModelBusinessCasual"},
		{"Business Female 2", "SkinsMenu.ModelBusinessFemale2"},
		{"Business Male", "SkinsMenu.ModelBusinessMale"},
		{"Business Young Female", "SkinsMenu.ModelBusinessYoungFemale"},
		{"Business Young Female 2", "SkinsMenu.ModelBusinessYoungFemale2"},
		{"Business Young Female 3", "SkinsMenu.ModelBusinessYoungFemale3"},
		{"Business Young Female 4", "SkinsMenu.ModelBusinessYoungFemale4"},
		{"Business Young Male", "SkinsMenu.ModelBusinessYoungMale"},
		{"Business Young Male 2", "SkinsMenu.ModelBusinessYoungMale2"},
		{"Business Young Male 3", "SkinsMenu.ModelBusinessYoungMale3"},
		{"Busker", "SkinsMenu.ModelBusker"},
		{"Car Buyer", "SkinsMenu.ModelCarBuyer"},
		{"Chef aka Head Cook", "SkinsMenu.ModelChefakaHeadCook"},
		{"Chef", "SkinsMenu.ModelChef"},
		{"Chemical Plant Security", "SkinsMenu.ModelChemicalPlantSecurity"},
		{"Chemical Plant Worker", "SkinsMenu.ModelChemicalPlantWorker"},
		{"Chinese Boss", "SkinsMenu.ModelChineseBoss"},
		{"Chinese Goon", "SkinsMenu.ModelChineseGoon"},
		{"Chinese Goon 2", "SkinsMenu.ModelChineseGoon2"},
		{"Chinese Goon 3", "SkinsMenu.ModelChineseGoon3"},
		{"Chinese Goon Older", "SkinsMenu.ModelChineseGoonOlder"},
		{"Clown", "SkinsMenu.ModelClown"},
		{"Construction Worker", "SkinsMenu.ModelConstructionWorker"},
		{"Construction Worker 2", "SkinsMenu.ModelConstructionWorker2"},
		{"Cop", "SkinsMenu.ModelCop"},
		{"Cop Female", "SkinsMenu.ModelCopFemale"},
		{"Cop Male", "SkinsMenu.ModelCopMale"},
		{"Corpse Female", "SkinsMenu.ModelCorpseFemale"},
		{"Corpse Young Female", "SkinsMenu.ModelCorpseYoungFemale"},
		{"Corpse Young Female 2", "SkinsMenu.ModelCorpseYoungFemale2"},
		{"Crew Member", "SkinsMenu.ModelCrewMember"},
		{"Customer", "SkinsMenu.ModelCustomer"},
		{"Cyclist Male", "SkinsMenu.ModelCyclistMale"},
		{"Cyclist Male 2", "SkinsMenu.ModelCyclistMale2"},
		{"Dead Hooker", "SkinsMenu.ModelDeadHooker"},
		{"Dealer", "SkinsMenu.ModelDealer"},
		{"Devin's Security", "SkinsMenu.ModelDevinsSecurity"},
		{"DOA Man", "SkinsMenu.ModelDOAMan"},
		{"Dock Worker", "SkinsMenu.ModelDockWorker"},
		{"Dock Worker 2", "SkinsMenu.ModelDockWorker2"},
		{"Doctor", "SkinsMenu.ModelDoctor"},
		{"Doorman", "SkinsMenu.ModelDoorman"},
		{"Downhill Cyclist", "SkinsMenu.ModelDownhillCyclist"},
		{"Downtown Female", "SkinsMenu.ModelDowntownFemale"},
		{"Downtown Male", "SkinsMenu.ModelDowntownMale"},
		{"Dressy Female", "SkinsMenu.ModelDressyFemale"},
		{"DW Airport Worker", "SkinsMenu.ModelDWAirportWorker"},
		{"East SA Female", "SkinsMenu.ModelEastSAFemale"},
		{"East SA Female 2", "SkinsMenu.ModelEastSAFemale2"},
		{"East SA Male", "SkinsMenu.ModelEastSAMale"},
		{"East SA Male 2", "SkinsMenu.ModelEastSAMale2"},
		{"East SA Young Female", "SkinsMenu.ModelEastSAYoungFemale"},
		{"East SA Young Female 2", "SkinsMenu.ModelEastSAYoungFemale2"},
		{"East SA Young Female 3", "SkinsMenu.ModelEastSAYoungFemale3"},
		{"East SA Young Male", "SkinsMenu.ModelEastSAYoungMale"},
		{"East SA Young Male 2", "SkinsMenu.ModelEastSAYoungMale2"},
		{"Epsilon Female", "SkinsMenu.ModelEpsilonFemale"},
		{"Epsilon Male", "SkinsMenu.ModelEpsilonMale"},
		{"Epsilon Male 2", "SkinsMenu.ModelEpsilonMale2"},
		{"Ex-Army Male", "SkinsMenu.ModelExArmyMale"},
		{"Ex-Mil Bum", "SkinsMenu.ModelExMilBum"},
		{"Factory Worker Female", "SkinsMenu.ModelFactoryWorkerFemale"},
		{"Factory Worker Male", "SkinsMenu.ModelFactoryWorkerMale"},
		{"Families CA Male", "SkinsMenu.ModelFamiliesCAMale"},
		{"Families DD Male", "SkinsMenu.ModelFamiliesDDMale"},
		{"Families DNF Male", "SkinsMenu.ModelFamiliesDNFMale"},
		{"Families Female", "SkinsMenu.ModelFamiliesFemale"},
		{"Families FOR Male", "SkinsMenu.ModelFamiliesFORMale"},
		{"Families Gang Member", "SkinsMenu.ModelFamiliesGangMember"},
		{"Farmer", "SkinsMenu.ModelFarmer"},
		{"Fat Black Female", "SkinsMenu.ModelFatBlackFemale"},
		{"Fat Cult Female", "SkinsMenu.ModelFatCultFemale"},
		{"Fat Latino Male", "SkinsMenu.ModelFatLatinoMale"},
		{"Fat White Female", "SkinsMenu.ModelFatWhiteFemale"},
		{"Female Agent", "SkinsMenu.ModelFemaleAgent"},
		{"FIB Architect", "SkinsMenu.ModelFIBArchitect"},
		{"FIB Mugger", "SkinsMenu.ModelFIBMugger"},
		{"FIB Office Worker", "SkinsMenu.ModelFIBOfficeWorker"},
		{"FIB Office Worker 2", "SkinsMenu.ModelFIBOfficeWorker2"},
		{"FIB Security", "SkinsMenu.ModelFIBSecurity"},
		{"FIB Suit", "SkinsMenu.ModelFIBSuit"},
		{"Financial Guru", "SkinsMenu.ModelFinancialGuru"},
		{"Fireman Male", "SkinsMenu.ModelFiremanMale"},
		{"Fitness Female", "SkinsMenu.ModelFitnessFemale"},
		{"Fitness Female 2", "SkinsMenu.ModelFitnessFemale2"},
		{"Gaffer", "SkinsMenu.ModelGaffer"},
		{"Garbage Worker", "SkinsMenu.ModelGarbageWorker"},
		{"Gardener", "SkinsMenu.ModelGardener"},
		{"Gay Male", "SkinsMenu.ModelGayMale"},
		{"Gay Male 2", "SkinsMenu.ModelGayMale2"},
		{"General Fat Male", "SkinsMenu.ModelGeneralFatMale"},
		{"General Fat Male 2", "SkinsMenu.ModelGeneralFatMale2"},
		{"General Hot Young Female", "SkinsMenu.ModelGeneralHotYoungFemale"},
		{"General Street Old Female", "SkinsMenu.ModelGeneralStreetOldFemale"},
		{"General Street Old Male", "SkinsMenu.ModelGeneralStreetOldMale"},
		{"General Street Young Male", "SkinsMenu.ModelGeneralStreetYoungMale"},
		{"General Street Young Male 2", "SkinsMenu.ModelGeneralStreetYoungMale2"},
		{"Golfer Male", "SkinsMenu.ModelGolferMale"},
		{"Golfer Young Female", "SkinsMenu.ModelGolferYoungFemale"},
		{"Golfer Young Male", "SkinsMenu.ModelGolferYoungMale"},
		{"Groom", "SkinsMenu.ModelGroom"},
		{"Grove Street Dealer", "SkinsMenu.ModelGroveStreetDealer"},
		{"Gun Vendor", "SkinsMenu.ModelGunVendor"},
		{"Hairdresser Male", "SkinsMenu.ModelHairdresserMale"},
		{"Hasidic Jew Male", "SkinsMenu.ModelHasidicJewMale"},
		{"Hasidic Jew Young Male", "SkinsMenu.ModelHasidicJewYoungMale"},
		{"Hick", "SkinsMenu.ModelHick"},
		{"High Security", "SkinsMenu.ModelHighSecurity"},
		{"High Security 2", "SkinsMenu.ModelHighSecurity2"},
		{"Highway Cop", "SkinsMenu.ModelHighwayCop"},
		{"Hiker Female", "SkinsMenu.ModelHikerFemale"},
		{"Hiker Male", "SkinsMenu.ModelHikerMale"},
		{"Hillbilly Male", "SkinsMenu.ModelHillbillyMale"},
		{"Hillbilly Male 2", "SkinsMenu.ModelHillbillyMale2"},
		{"Hippie Female", "SkinsMenu.ModelHippieFemale"},
		{"Hippie Male", "SkinsMenu.ModelHippieMale"},
		{"Hippie Male 2", "SkinsMenu.ModelHippieMale2"},
		{"Hipster", "SkinsMenu.ModelHipster"},
		{"Hipster Female", "SkinsMenu.ModelHipsterFemale"},
		{"Hipster Female 2", "SkinsMenu.ModelHipsterFemale2"},
		{"Hipster Female 3", "SkinsMenu.ModelHipsterFemale3"},
		{"Hipster Female 4", "SkinsMenu.ModelHipsterFemale4"},
		{"Hipster Male", "SkinsMenu.ModelHipsterMale"},
		{"Hipster Male 2", "SkinsMenu.ModelHipsterMale2"},
		{"Hipster Male 3", "SkinsMenu.ModelHipsterMale3"},
		{"Hooker", "SkinsMenu.ModelHooker"},
		{"Hooker 2", "SkinsMenu.ModelHooker2"},
		{"Hooker 3", "SkinsMenu.ModelHooker3"},
		{"Hospital Scrubs Female", "SkinsMenu.ModelHospitalScrubsFemale"},
		{"Hot Posh Female", "SkinsMenu.ModelHotPoshFemale"},
		{"Hunter", "SkinsMenu.ModelHunter"},
		{"IAA Security", "SkinsMenu.ModelIAASecurity"},
		{"Indian Male", "SkinsMenu.ModelIndianMale"},
		{"Indian Old Female", "SkinsMenu.ModelIndianOldFemale"},
		{"Indian Young Female", "SkinsMenu.ModelIndianYoungFemale"},
		{"Indian Young Male", "SkinsMenu.ModelIndianYoungMale"},
		{"Janitor", "SkinsMenu.ModelJanitor"},
		{"Jewel Heist Driver", "SkinsMenu.ModelJewelHeistDriver"},
		{"Jewel Heist Hacker", "SkinsMenu.ModelJewelHeistHacker"},
		{"Jewel Thief", "SkinsMenu.ModelJewelThief"},
		{"Jeweller Assistant", "SkinsMenu.ModelJewellerAssistant"},
		{"Jeweller Security", "SkinsMenu.ModelJewellerSecurity"},
		{"Jogger Female", "SkinsMenu.ModelJoggerFemale"},
		{"Jogger Male", "SkinsMenu.ModelJoggerMale"},
		{"Jogger Male 2", "SkinsMenu.ModelJoggerMale2"},
		{"Juggalo Female", "SkinsMenu.ModelJuggaloFemale"},
		{"Juggalo Male", "SkinsMenu.ModelJuggaloMale"},
		{"Korean Boss", "SkinsMenu.ModelKoreanBoss"},
		{"Korean Female", "SkinsMenu.ModelKoreanFemale"},
		{"Korean Female 2", "SkinsMenu.ModelKoreanFemale2"},
		{"Korean Lieutenant", "SkinsMenu.ModelKoreanLieutenant"},
		{"Korean Male", "SkinsMenu.ModelKoreanMale"},
		{"Korean Old Female", "SkinsMenu.ModelKoreanOldFemale"},
		{"Korean Old Male", "SkinsMenu.ModelKoreanOldMale"},
		{"Korean Young Male", "SkinsMenu.ModelKoreanYoungMale"},
		{"Korean Young Male 2", "SkinsMenu.ModelKoreanYoungMale2"},
		{"Korean Young Male 3", "SkinsMenu.ModelKoreanYoungMale3"},
		{"Korean Young Male 4", "SkinsMenu.ModelKoreanYoungMale4"},
		{"Latino Handyman Male", "SkinsMenu.ModelLatinoHandymanMale"},
		{"Latino Street Male 2", "SkinsMenu.ModelLatinoStreetMale2"},
		{"Latino Street Young Male", "SkinsMenu.ModelLatinoStreetYoungMale"},
		{"Latino Young Male", "SkinsMenu.ModelLatinoYoungMale"},
		{"Line Cook", "SkinsMenu.ModelLineCook"},
		{"LS Metro Worker Male", "SkinsMenu.ModelLSMetroWorkerMale"},
		{"Maid", "SkinsMenu.ModelMaid"},
		{"Malibu Male", "SkinsMenu.ModelMalibuMale"},
		{"Mariachi", "SkinsMenu.ModelMariachi"},
		{"Marine", "SkinsMenu.ModelMarine"},
		{"Marine 2", "SkinsMenu.ModelMarine2"},
		{"Marine 3", "SkinsMenu.ModelMarine3"},
		{"Marine Young", "SkinsMenu.ModelMarineYoung"},
		{"Marine Young 2", "SkinsMenu.ModelMarineYoung2"},
		{"Mechanic", "SkinsMenu.ModelMechanic"},
		{"Mechanic 2", "SkinsMenu.ModelMechanic2"},
		{"Merryweather Merc", "SkinsMenu.ModelMerryweatherMerc"},
		{"Meth Addict", "SkinsMenu.ModelMethAddict"},
		{"Mexican", "SkinsMenu.ModelMexican"},
		{"Mexican Boss", "SkinsMenu.ModelMexicanBoss"},
		{"Mexican Boss 2", "SkinsMenu.ModelMexicanBoss2"},
		{"Mexican Gang Member", "SkinsMenu.ModelMexicanGangMember"},
		{"Mexican Goon", "SkinsMenu.ModelMexicanGoon"},
		{"Mexican Goon 2", "SkinsMenu.ModelMexicanGoon2"},
		{"Mexican Goon 3", "SkinsMenu.ModelMexicanGoon3"},
		{"Mexican Labourer", "SkinsMenu.ModelMexicanLabourer"},
		{"Mexican Rural", "SkinsMenu.ModelMexicanRural"},
		{"Mexican Thug", "SkinsMenu.ModelMexicanThug"},
		{"Migrant Female", "SkinsMenu.ModelMigrantFemale"},
		{"Migrant Male", "SkinsMenu.ModelMigrantMale"},
		{"Mime Artist", "SkinsMenu.ModelMimeArtist"},
		{"Money Man", "SkinsMenu.ModelMoneyMan"},
		{"Motocross Biker", "SkinsMenu.ModelMotocrossBiker"},
		{"Motocross Biker 2", "SkinsMenu.ModelMotocrossBiker2"},
		{"Movie Astronaut", "SkinsMenu.ModelMovieAstronaut"},
		{"Movie Director", "SkinsMenu.ModelMovieDirector"},
		{"Movie Premiere Female", "SkinsMenu.ModelMoviePremiereFemale"},
		{"Movie Premiere Male", "SkinsMenu.ModelMoviePremiereMale"},
		{"Movie Star Female", "SkinsMenu.ModelMovieStarFemale"},
		{"Old Man 1", "SkinsMenu.ModelOldMan1"},
		{"Old Man 2", "SkinsMenu.ModelOldMan2"},
		{"Paparazzi Male", "SkinsMenu.ModelPaparazziMale"},
		{"Paparazzi Young Male", "SkinsMenu.ModelPaparazziYoungMale"},
		{"Paramedic", "SkinsMenu.ModelParamedic"},
		{"Pilot", "SkinsMenu.ModelPilot"},
		{"Pilot 2", "SkinsMenu.ModelPilot2"},
		{"Pilot 3", "SkinsMenu.ModelPilot3"},
		{"Polynesian", "SkinsMenu.ModelPolynesian"},
		{"Polynesian Goon", "SkinsMenu.ModelPolynesianGoon"},
		{"Polynesian Goon 2", "SkinsMenu.ModelPolynesianGoon2"},
		{"Polynesian Young", "SkinsMenu.ModelPolynesianYoung"},
		{"Porn Dude", "SkinsMenu.ModelPornDude"},
		{"Postal Worker Male", "SkinsMenu.ModelPostalWorkerMale"},
		{"Postal Worker Male 2", "SkinsMenu.ModelPostalWorkerMale2"},
		{"Priest", "SkinsMenu.ModelPriest"},
		{"Princess", "SkinsMenu.ModelPrincess"},
		{"Prison Guard", "SkinsMenu.ModelPrisonGuard"},
		{"Prisoner", "SkinsMenu.ModelPrisoner"},
		{"Prisoner 2", "SkinsMenu.ModelPrisoner2"},
		{"Prisoner (Muscular)", "SkinsMenu.ModelPrisonerMuscular"},
		{"Prologue Driver", "SkinsMenu.ModelPrologueDriver"},
		{"Prologue Host Female", "SkinsMenu.ModelPrologueHostFemale"},
		{"Prologue Host Male", "SkinsMenu.ModelPrologueHostMale"},
		{"Prologue Host Old Female", "SkinsMenu.ModelPrologueHostOldFemale"},
		{"Prologue Mourner Female", "SkinsMenu.ModelPrologueMournerFemale"},
		{"Prologue Mourner Male", "SkinsMenu.ModelPrologueMournerMale"},
		{"Prologue Security", "SkinsMenu.ModelPrologueSecurity"},
		{"Prologue Security (Shot)", "SkinsMenu.ModelPrologueSecurityShot"},
		{"Prologue Security 2", "SkinsMenu.ModelPrologueSecurity2"},
		{"Ranger Female", "SkinsMenu.ModelRangerFemale"},
		{"Ranger Male", "SkinsMenu.ModelRangerMale"},
		{"Reporter", "SkinsMenu.ModelReporter"},
		{"Rival Paparazzo", "SkinsMenu.ModelRivalPaparazzo"},
		{"Road Cyclist", "SkinsMenu.ModelRoadCyclist"},
		{"Robber", "SkinsMenu.ModelRobber"},
		{"Rural Meth Addict Female", "SkinsMenu.ModelRuralMethAddictFemale"},
		{"Rural Meth Addict Male", "SkinsMenu.ModelRuralMethAddictMale"},
		{"Russian Drunk", "SkinsMenu.ModelRussianDrunk"},
		{"Sales Assistant (High-End)", "SkinsMenu.ModelSalesAssistantHighEnd"},
		{"Sales Assistant (Low-End)", "SkinsMenu.ModelSalesAssistantLowEnd"},
		{"Sales Assistant (Mask Stall)", "SkinsMenu.ModelSalesAssistantMaskStall"},
		{"Sales Assistant (Mid-Price)", "SkinsMenu.ModelSalesAssistantMidPrice"},
		{"Salton Female", "SkinsMenu.ModelSaltonFemale"},
		{"Salton Male", "SkinsMenu.ModelSaltonMale"},
		{"Salton Male 2", "SkinsMenu.ModelSaltonMale2"},
		{"Salton Male 3", "SkinsMenu.ModelSaltonMale3"},
		{"Salton Male 4", "SkinsMenu.ModelSaltonMale4"},
		{"Salton Old Female", "SkinsMenu.ModelSaltonOldFemale"},
		{"Salton Old Male", "SkinsMenu.ModelSaltonOldMale"},
		{"Salton Young Male", "SkinsMenu.ModelSaltonYoungMale"},
		{"Salvadoran Boss", "SkinsMenu.ModelSalvadoranBoss"},
		{"Salvadoran Goon", "SkinsMenu.ModelSalvadoranGoon"},
		{"Salvadoran Goon 2", "SkinsMenu.ModelSalvadoranGoon2"},
		{"Salvadoran Goon 3", "SkinsMenu.ModelSalvadoranGoon3"},
		{"Scientist", "SkinsMenu.ModelScientist"},
		{"Screenwriter", "SkinsMenu.ModelScreenwriter"},
		{"Security Guard", "SkinsMenu.ModelSecurityGuard"},
		{"Sheriff Female", "SkinsMenu.ModelSheriffFemale"},
		{"Sheriff Male", "SkinsMenu.ModelSheriffMale"},
		{"Shopkeeper", "SkinsMenu.ModelShopkeeper"},
		{"Skater Female", "SkinsMenu.ModelSkaterFemale"},
		{"Skater Male", "SkinsMenu.ModelSkaterMale"},
		{"Skater Young Male", "SkinsMenu.ModelSkaterYoungMale"},
		{"Skater Young Male 2", "SkinsMenu.ModelSkaterYoungMale2"},
		{"Skid Row Female", "SkinsMenu.ModelSkidRowFemale"},
		{"Skid Row Male", "SkinsMenu.ModelSkidRowMale"},
		{"Snow Cop Male", "SkinsMenu.ModelSnowCopMale"},
		{"South Central Female", "SkinsMenu.ModelSouthCentralFemale"},
		{"South Central Female 2", "SkinsMenu.ModelSouthCentralFemale2"},
		{"South Central Latino Male", "SkinsMenu.ModelSouthCentralLatinoMale"},
		{"South Central Male", "SkinsMenu.ModelSouthCentralMale"},
		{"South Central Male 2", "SkinsMenu.ModelSouthCentralMale2"},
		{"South Central Male 3", "SkinsMenu.ModelSouthCentralMale3"},
		{"South Central Male 4", "SkinsMenu.ModelSouthCentralMale4"},
		{"South Central MC Female", "SkinsMenu.ModelSouthCentralMCFemale"},
		{"South Central Old Female", "SkinsMenu.ModelSouthCentralOldFemale"},
		{"South Central Old Female 2", "SkinsMenu.ModelSouthCentralOldFemale2"},
		{"South Central Old Male", "SkinsMenu.ModelSouthCentralOldMale"},
		{"South Central Old Male 2", "SkinsMenu.ModelSouthCentralOldMale2"},
		{"South Central Old Male 3", "SkinsMenu.ModelSouthCentralOldMale3"},
		{"South Central Young Female", "SkinsMenu.ModelSouthCentralYoungFemale"},
		{"South Central Young Female 2", "SkinsMenu.ModelSouthCentralYoungFemale2"},
		{"South Central Young Female 3", "SkinsMenu.ModelSouthCentralYoungFemale3"},
		{"South Central Young Male", "SkinsMenu.ModelSouthCentralYoungMale"},
		{"South Central Young Male 2", "SkinsMenu.ModelSouthCentralYoungMale2"},
		{"South Central Young Male 3", "SkinsMenu.ModelSouthCentralYoungMale3"},
		{"South Central Young Male 4", "SkinsMenu.ModelSouthCentralYoungMale4"},
		{"Sports Biker", "SkinsMenu.ModelSportsBiker"},
		{"Spy Actor", "SkinsMenu.ModelSpyActor"},
		{"Spy Actress", "SkinsMenu.ModelSpyActress"},
		{"Stag Party Groom", "SkinsMenu.ModelStagPartyGroom"},
		{"Street Performer", "SkinsMenu.ModelStreetPerformer"},
		{"Street Preacher", "SkinsMenu.ModelStreetPreacher"},
		{"Street Punk", "SkinsMenu.ModelStreetPunk"},
		{"Street Punk 2", "SkinsMenu.ModelStreetPunk2"},
		{"Street Vendor", "SkinsMenu.ModelStreetVendor"},
		{"Street Vendor Young", "SkinsMenu.ModelStreetVendorYoung"},
		{"Stripper", "SkinsMenu.ModelStripper"},
		{"Stripper 2", "SkinsMenu.ModelStripper2"},
		{"Sunbather Male", "SkinsMenu.ModelSunbatherMale"},
		{"Surfer", "SkinsMenu.ModelSurfer"},
		{"SWAT", "SkinsMenu.ModelSWAT"},
		{"Sweatshop Worker", "SkinsMenu.ModelSweatshopWorker"},
		{"Sweatshop Worker Young", "SkinsMenu.ModelSweatshopWorkerYoung"},
		{"Tattoo Artist", "SkinsMenu.ModelTattooArtist"},
		{"Tennis Coach", "SkinsMenu.ModelTennisCoach"},
		{"Tennis Player Female", "SkinsMenu.ModelTennisPlayerFemale"},
		{"Tennis Player Male", "SkinsMenu.ModelTennisPlayerMale"},
		{"Topless", "SkinsMenu.ModelTopless"},
		{"Tourist Female", "SkinsMenu.ModelTouristFemale"},
		{"Tourist Male", "SkinsMenu.ModelTouristMale"},
		{"Tourist Young Female", "SkinsMenu.ModelTouristYoungFemale"},
		{"Tourist Young Female 2", "SkinsMenu.ModelTouristYoungFemale2"},
		{"Traffic Warden", "SkinsMenu.ModelTrafficWarden"},
		{"Tramp Female", "SkinsMenu.ModelTrampFemale"},
		{"Tramp Male", "SkinsMenu.ModelTrampMale"},
		{"Tramp Old Male", "SkinsMenu.ModelTrampOldMale"},
		{"Tramp Old Male 2", "SkinsMenu.ModelTrampOldMale2"},
		{"Transport Worker Male", "SkinsMenu.ModelTransportWorkerMale"},
		{"Transvestite Male", "SkinsMenu.ModelTransvestiteMale"},
		{"Transvestite Male 2", "SkinsMenu.ModelTransvestiteMale2"},
		{"Trucker Male", "SkinsMenu.ModelTruckerMale"},
		{"UPS Driver", "SkinsMenu.ModelUPSDriver"},
		{"UPS Driver 2", "SkinsMenu.ModelUPSDriver2"},
		{"US Coastguard", "SkinsMenu.ModelUSCoastguard"},
		{"Vagos Female", "SkinsMenu.ModelVagosFemale"},
		{"Valet", "SkinsMenu.ModelValet"},
		{"Vespucci Beach Male", "SkinsMenu.ModelVespucciBeachMale"},
		{"Vespucci Beach Male 2", "SkinsMenu.ModelVespucciBeachMale2"},
		{"Vinewood Douche", "SkinsMenu.ModelVinewoodDouche"},
		{"Vinewood Female", "SkinsMenu.ModelVinewoodFemale"},
		{"Vinewood Female 2", "SkinsMenu.ModelVinewoodFemale2"},
		{"Vinewood Female 3", "SkinsMenu.ModelVinewoodFemale3"},
		{"Vinewood Female 4", "SkinsMenu.ModelVinewoodFemale4"},
		{"Vinewood Male", "SkinsMenu.ModelVinewoodMale"},
		{"Vinewood Male 2", "SkinsMenu.ModelVinewoodMale2"},
		{"Vinewood Male 3", "SkinsMenu.ModelVinewoodMale3"},
		{"Vinewood Male 4", "SkinsMenu.ModelVinewoodMale4"},
		{"Waiter", "SkinsMenu.ModelWaiter"},
		{"White Street Male", "SkinsMenu.ModelWhiteStreetMale"},
		{"White Street Male 2", "SkinsMenu.ModelWhiteStreetMale2"},
		{"Window Cleaner", "SkinsMenu.ModelWindowCleaner"},
		{"Yoga Female", "SkinsMenu.ModelYogaFemale"},
		{"Yoga Male", "SkinsMenu.ModelYogaMale"},
		{"Zombie1", "SkinsMenu.ModelZombie1"},
		{"Zombie2", "SkinsMenu.ModelZombie2"},
		{"Zombie3", "SkinsMenu.ModelZombie3"},
		{"Acid Lab Cook", "SkinsMenu.ModelAcidLabCook"},
		{"Bail Office", "SkinsMenu.ModelBailOffice"},
		{"Ballas Leader", "SkinsMenu.ModelBallasLeader"},
		{"Bank Robber", "SkinsMenu.ModelBankRobber"},
		{"Bounty Target 1", "SkinsMenu.ModelBountyTarget1"},
		{"Bounty Target 2", "SkinsMenu.ModelBountyTarget2"},
		{"Bounty Target 3", "SkinsMenu.ModelBountyTarget3"},
		{"Bounty Target 4", "SkinsMenu.ModelBountyTarget4"},
		{"Bounty Target 6", "SkinsMenu.ModelBountyTarget6"},
		{"Car Club Female", "SkinsMenu.ModelCarClubFemale"},
		{"Car Club Female 2", "SkinsMenu.ModelCarClubFemale2"},
		{"Car Club Male 2", "SkinsMenu.ModelCarClubMale2"},
		{"Cartel Goons", "SkinsMenu.ModelCartelGoons"},
		{"Call Girl 1", "SkinsMenu.ModelCallGirl1"},
		{"Call Girl 2", "SkinsMenu.ModelCallGirl2"},
		{"Chef (CS)", "SkinsMenu.ModelChefCS"},
		{"Chef (IG)", "SkinsMenu.ModelChefIG"},
		{"Clifford's Juggernaut", "SkinsMenu.ModelCliffordsJuggernaut"},
		{"Club Bartender Female", "SkinsMenu.ModelClubBartenderFemale"},
		{"Club Bouncer", "SkinsMenu.ModelClubBouncer"},
		{"Club Customer Female", "SkinsMenu.ModelClubCustomerFemale"},
		{"Club Customer Male", "SkinsMenu.ModelClubCustomerMale"},
		{"Dance Party Coordinator", "SkinsMenu.ModelDancePartyCoordinator"},
		{"Entourage A", "SkinsMenu.ModelEntourageA"},
		{"Entourage B", "SkinsMenu.ModelEntourageB"},
		{"Female Club Dancer (Burlesque)", "SkinsMenu.ModelFemaleClubDancerBurlesque"},
		{"Female Club Dancer (Leather)", "SkinsMenu.ModelFemaleClubDancerLeather"},
		{"Female Club Dancer (Rave)", "SkinsMenu.ModelFemaleClubDancerRave"},
		{"Field Worker", "SkinsMenu.ModelFieldWorker"},
		{"Fooliganz Goon (female)", "SkinsMenu.ModelFooliganzGoonfemale"},
		{"Fooliganz Goon (male)", "SkinsMenu.ModelFooliganzGoonmale"},
		{"Friedlander Goon", "SkinsMenu.ModelFriedlanderGoon"},
		{"Generic DJ", "SkinsMenu.ModelGenericDJ"},
		{"Generic Street (Male)", "SkinsMenu.ModelGenericStreetMale"},
		{"Golfer A", "SkinsMenu.ModelGolferA"},
		{"Golfer B", "SkinsMenu.ModelGolferB"},
		{"Goons 1", "SkinsMenu.ModelGoons1"},
		{"Gun Van Seller", "SkinsMenu.ModelGunVanSeller"},
		{"Hazmat Worker", "SkinsMenu.ModelHazmatWorker"},
		{"Hippy Leader (IG)", "SkinsMenu.ModelHippyLeaderIG"},
		{"Male Club Dancer (Burlesque)", "SkinsMenu.ModelMaleClubDancerBurlesque"},
		{"Male Club Dancer (Leather)", "SkinsMenu.ModelMaleClubDancerLeather"},
		{"Male Club Dancer (Rave)", "SkinsMenu.ModelMaleClubDancerRave"},
		{"Music Locker Barman", "SkinsMenu.ModelMusicLockerBarman"},
		{"Music Locker Bouncer 1", "SkinsMenu.ModelMusicLockerBouncer1"},
		{"Music Locker Bouncer 2", "SkinsMenu.ModelMusicLockerBouncer2"},
		{"Musician", "SkinsMenu.ModelMusician"},
		{"Old Rich Guy", "SkinsMenu.ModelOldRichGuy"},
		{"Party Girl", "SkinsMenu.ModelPartyGirl"},
		{"Party Man 1", "SkinsMenu.ModelPartyMan1"},
		{"Party Man 2", "SkinsMenu.ModelPartyMan2"},
		{"Party Promo", "SkinsMenu.ModelPartyPromo"},
		{"Race Manager", "SkinsMenu.ModelRaceManager"},
		{"Retail Stuff", "SkinsMenu.ModelRetailStuff"},
		{"Req Officer", "SkinsMenu.ModelReqOfficer"},
		{"Security 5", "SkinsMenu.ModelSecurity5"},
		{"Security A", "SkinsMenu.ModelSecurityA"},
		{"Sound Eng", "SkinsMenu.ModelSoundEng"},
		{"Sound Eng 2", "SkinsMenu.ModelSoundEng2"},
		{"Studio Assist 1", "SkinsMenu.ModelStudioAssist1"},
		{"Studio Assist 2", "SkinsMenu.ModelStudioAssist2"},
		{"Studio Party 01", "SkinsMenu.ModelStudioParty01"},
		{"Studio Party 1", "SkinsMenu.ModelStudioParty1"},
		{"Studio Party 2", "SkinsMenu.ModelStudioParty2"},
		{"Studio Party Y", "SkinsMenu.ModelStudioPartyY"},
		{"Studio Producer", "SkinsMenu.ModelStudioProducer"},
		{"Sub Captain", "SkinsMenu.ModelSubCaptain"},
		{"Sub Crew", "SkinsMenu.ModelSubCrew"},
		{"Warehouse Technician", "SkinsMenu.ModelWarehouseTechnician"},
		{"West Security", "SkinsMenu.ModelWestSecurity"},
		{"Generic Biker (Male)", "SkinsMenu.ModelGenericBikerMale"},
		{"Generic Biker (Female)", "SkinsMenu.ModelGenericBikerFemale"},
		{"Generic Thug (Male)", "SkinsMenu.ModelGenericThugMale"},
		{"Warehouse Boss", "SkinsMenu.ModelWarehouseBoss"},
		{"Warehouse Worker (Male)", "SkinsMenu.ModelWarehouseWorkerMale"},
		{"Warehouse Worker (Female)", "SkinsMenu.ModelWarehouseWorkerFemale"},
		{"Juggernaut 2", "SkinsMenu.ModelJuggernaut2"},
		{"Alien", "SkinsMenu.ModelAlien"},
		{"Ballas OG", "SkinsMenu.ModelBallasOG"},
		{"Best Man", "SkinsMenu.ModelBestMan"},
		{"Beverly Hills Female", "SkinsMenu.ModelBeverlyHillsFemale"},
		{"Beverly Hills Female 2", "SkinsMenu.ModelBeverlyHillsFemale2"},
		{"Beverly Hills Male", "SkinsMenu.ModelBeverlyHillsMale"},
		{"Beverly Hills Male 2", "SkinsMenu.ModelBeverlyHillsMale2"},
		{"Beverly Hills Young Female", "SkinsMenu.ModelBeverlyHillsYoungFemale"},
		{"Beverly Hills Young Female 2", "SkinsMenu.ModelBeverlyHillsYoungFemale2"},
		{"Beverly Hills Young Female 3", "SkinsMenu.ModelBeverlyHillsYoungFemale3"},
		{"Beverly Hills Young Female 4", "SkinsMenu.ModelBeverlyHillsYoungFemale4"},
		{"Beverly Hills Young Male", "SkinsMenu.ModelBeverlyHillsYoungMale"},
		{"Beverly Hills Young Male 2", "SkinsMenu.ModelBeverlyHillsYoungMale2"},
		{"Bigfoot", "SkinsMenu.ModelBigfoot"},
		{"Billionaire", "SkinsMenu.ModelBillionaire"},
		{"FOS Rep", "SkinsMenu.ModelFOSRep"},
		{"Grip", "SkinsMenu.ModelGrip"},
		{"Jetskier", "SkinsMenu.ModelJetskier"},
		{"Kifflom Guy", "SkinsMenu.ModelKifflomGuy"},
		{"Life Invader Male 1", "SkinsMenu.ModelLifeInvaderMale1"},
		{"Life Invader Male 2", "SkinsMenu.ModelLifeInvaderMale2"},
		{"OG Boss", "SkinsMenu.ModelOGBoss"},
		{"Party Target", "SkinsMenu.ModelPartyTarget"},
		{"Partygoer", "SkinsMenu.ModelPartygoer"},
		{"Pest Control", "SkinsMenu.ModelPestControl"},
		{"The Lost MC Female", "SkinsMenu.ModelTheLostMCFemale"},
		{"The Lost MC Male", "SkinsMenu.ModelTheLostMCMale"},
		{"The Lost MC Male 2", "SkinsMenu.ModelTheLostMCMale2"},
		{"The Lost MC Male 3", "SkinsMenu.ModelTheLostMCMale3"},
		{"United Paper Man", "SkinsMenu.ModelUnitedPaperMan"},
		{"Furry (IG)", "SkinsMenu.ModelFurryIG"},
		{"Fooliganz 1", "SkinsMenu.ModelFooliganz1"},
		{"Fooliganz 2", "SkinsMenu.ModelFooliganz2"},
		{"Avon's Goon", "SkinsMenu.ModelAvonsGoon"},
		{"Bogdan's Goon", "SkinsMenu.ModelBogdansGoon"},
		{"Drug Dealer", "SkinsMenu.ModelDrugDealer"},
		{"Vagos Leader", "SkinsMenu.ModelVagosLeader"},
		{"Slasher", "SkinsMenu.ModelSlasher"},
		{"Yeti", "SkinsMenu.ModelYeti"},
		{"Yulemonster", "SkinsMenu.ModelYulemonster"},
		{"Mode 1", "Common.Mode1"},
		{"Mode 2", "Common.Mode2"},
		{"No Regeneration", "MainMenu.NoRegeneration"},
		{"1x (Normal)", "MainMenu.OneXNormal"},
		{"Mistress", "SkinsMenu.ModelMistress"},
		{"Tatoo", "SkinsMenu.ModelTatoo"},
		{"Tatoocust", "SkinsMenu.ModelTatoocust"},
		{"VIP Charter Pilot", "SkinsMenu.ModelVIPCharterPilot"},
		{"Unchanged", "AreaEffectMenu.Unchanged"},
		{"Strippers", "AreaEffectMenu.Strippers"},
		{"Zombies", "AreaEffectMenu.Zombies"},
		{"Small Arms", "WeaponMenu.SmallArms"},
		{"Rifles", "WeaponMenu.Rifles"},
		{"Heavy", "WeaponMenu.Heavy"},
		{"Explosives", "WeaponMenu.Explosives"},
		{"Azteca", "SkinsMenu.ModelAzteca"},
		{"Car 3 Guy 1", "SkinsMenu.ModelCar3Guy1"},
		{"Car 3 Guy 2", "SkinsMenu.ModelCar3Guy2"},
		{"Moped Guy", "SkinsMenu.ModelMopedGuy"},
		{"Movie Star", "SkinsMenu.ModelMovieStar"},
		{"Old Man", "SkinsMenu.ModelOldMan"},
		{"Ranger", "SkinsMenu.ModelRanger"},
		{"Stranger", "SkinsMenu.ModelStranger"},
		{"Tramp", "SkinsMenu.ModelTramp"},
		{"Vagos", "SkinsMenu.ModelVagos"},
	};
	auto it = menuTextKeys.find(englishText);
	if(it != menuTextKeys.end()){
		return tr(it->second, englishText);
	}
	const std::string mphSuffix = " (MPH)";
	if(englishText.size() >= mphSuffix.size() &&
		englishText.compare(englishText.size() - mphSuffix.size(), mphSuffix.size(), mphSuffix) == 0){
		return englishText.substr(0, englishText.size() - mphSuffix.size()) + " (" + tr("Common.MPH", "MPH") + ")";
	}
	const std::string mphSuffixPlain = " MPH";
	if(englishText.size() >= mphSuffixPlain.size() &&
		englishText.compare(englishText.size() - mphSuffixPlain.size(), mphSuffixPlain.size(), mphSuffixPlain) == 0){
		return englishText.substr(0, englishText.size() - mphSuffixPlain.size()) + " " + tr("Common.MPH", "MPH");
	}
	return englishText;
}""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    """void draw_menu_header_line(std::string caption, float lineWidth, float lineHeight, float lineTop, float lineLeft, float textLeft, bool active, bool rescaleText = true, int curPage = 1, int pageCount = 1){""",
    """void draw_menu_header_line(std::string caption, float lineWidth, float lineHeight, float lineTop, float lineLeft, float textLeft, bool active, bool rescaleText = true, int curPage = 1, int pageCount = 1){
	caption = tr_menu_text(caption);""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    """set_status_text("Current health modified");""",
    """set_status_text(tr("MainMenu.CurrentHealthModified", "Current health modified"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    """set_status_text("Maximum health modified");""",
    """set_status_text(tr("MainMenu.MaximumHealthModified", "Maximum health modified"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    """set_status_text("Current armor modified");""",
    """set_status_text(tr("MainMenu.CurrentArmorModified", "Current armor modified"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    """set_status_text("Maximum armor modified");""",
    """set_status_text(tr("MainMenu.MaximumArmorModified", "Maximum armor modified"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    """set_status_text("Whoops, nothing to see here");""",
    """set_status_text(tr("MainMenu.WhoopsNothingToSeeHere", "Whoops, nothing to see here"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.cpp", []).append((
    """void draw_menu_line(std::string caption, float lineWidth, float lineHeight, float lineTop, float lineLeft, float textLeft, bool active, bool title, bool rescaleText){""",
    """void draw_menu_line(std::string caption, float lineWidth, float lineHeight, float lineTop, float lineLeft, float textLeft, bool active, bool title, bool rescaleText){
	caption = tr_menu_text(caption);""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.cpp", []).append((
    """return this->captions().at(this->value);""",
    """return tr_menu_text(this->captions().at(this->value));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.cpp", []).append((
    """cash >= 0 ? set_status_text("Cash added") : set_status_text("Cash removed");""",
    """cash >= 0 ? set_status_text(tr("MainMenu.CashAdded", "Cash added")) : set_status_text(tr("MainMenu.CashRemoved", "Cash removed"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """return "Unknown Explosion ID " + std::to_string(id);""",
    """return tr("PropsMenu.UnknownExplosionIDPrefix", "Unknown Explosion ID ") + std::to_string(id);""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label A");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "A");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label B");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "B");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label C");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "C");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label D");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "D");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label E");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "E");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label F");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "F");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label G");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "G");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label H");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "H");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label J");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "J");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """set_status_text_centre_screen("Null prop - label K");""",
    """set_status_text_centre_screen(tr("PropsMenu.NullPropLabelPrefix", "Null prop - label ") + "K");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/script.cpp", []).append((
    """~HUD_COLOUR_WHITE~ ver. ~HUD_COLOUR_MENU_YELLOW~""",
    """~HUD_COLOUR_WHITE~" + tr("MainMenu.VersionPrefix", " ver. ") + "~HUD_COLOUR_MENU_YELLOW~""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/vehicle_weapons.cpp", []).append((
    """set_status_text("Player isn't in a vehicle");""",
    """set_status_text(tr("VehicleMenu.PlayerIsnTInAVehicle", "Player isn't in a vehicle"));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/vehicle_weapons.cpp", []).append((
    """toggleItem->caption = "Enable Bomb-Door Camera";""",
    """toggleItem->caption = tr("VehicleWeaponsMenu.EnableBombDoorCamera", "Enable Bomb-Door Camera");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/vehicle_weapons.cpp", []).append((
    """toggleItem->caption = "Enable Auto-Pilot";""",
    """toggleItem->caption = tr("VehicleWeaponsMenu.EnableAutoPilot", "Enable Auto-Pilot");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/vehicle_weapons.cpp", []).append((
    """chooseTrimColor->caption = "Trim Color ~HUD_COLOUR_GREYLIGHT~(161)";""",
    """chooseTrimColor->caption = tr("InteriorColsMenu.TrimColorHUDCOLOURGREYLIGHT161", "Trim Color ~HUD_COLOUR_GREYLIGHT~(161)");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/weapons.cpp", []).append((
    """item->caption = label.empty() ? ("Livery " + std::to_string(i)) : label;""",
    """item->caption = label.empty() ? (tr("WeaponMenu.LiveryNumberPrefix", "Livery ") + std::to_string(i)) : label;""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Sun";""",
    """return tr("TimeMenu.DaySun", "Sun");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Mon";""",
    """return tr("TimeMenu.DayMon", "Mon");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Tue";""",
    """return tr("TimeMenu.DayTue", "Tue");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Wed";""",
    """return tr("TimeMenu.DayWed", "Wed");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Thu";""",
    """return tr("TimeMenu.DayThu", "Thu");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Fri";""",
    """return tr("TimeMenu.DayFri", "Fri");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    """return "Sat";""",
    """return tr("TimeMenu.DaySat", "Sat");""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehmodmenu.cpp", []).append((
    """return ("Modded Plate " + std::to_string(index - 5));""",
    """return (tr("VehModMenu.ModdedPlatePrefix", "Modded Plate ") + std::to_string(index - 5));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.cpp", []).append((
    """SEAT_NAMES.push_back("Rear Passenger " + std::to_string(i + 1));""",
    """SEAT_NAMES.push_back(tr("VehicleMenu.RearPassengerPrefix", "Rear Passenger ") + std::to_string(i + 1));""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/paintmenu.cpp", []).append((
    """item->caption = paints.at(a).name;""",
    """item->caption = tr("PaintMenu.ColourId" + std::to_string(paints.at(a).colorIndex), paints.at(a).name);""",
    1,
))

# Localize the custom Windows file-dialog filter caption.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/file_dialog.cpp", []).append((
    '''#include "file_dialog.h"''',
    '''#include "file_dialog.h"
#include "../io/translation.h"''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/file_dialog.cpp", []).append((
    r"""ofn.lpstrFilter = "ENT XML Files\0*.XML\0\0";""",
    r"""std::string fileFilter = tr("Common.ENTXMLFiles", "ENT XML Files");
    fileFilter.push_back('\0');
    fileFilter += "*.XML";
    fileFilter.push_back('\0');
    fileFilter.push_back('\0');
    ofn.lpstrFilter = fileFilter.c_str();""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/file_dialog.cpp", []).append((
    r"""sfn.lpstrFilter = "ENT XML Files\0*.XML\0\0";""",
    r"""std::string fileFilter = tr("Common.ENTXMLFiles", "ENT XML Files");
    fileFilter.push_back('\0');
    fileFilter += "*.XML";
    fileFilter.push_back('\0');
    fileFilter.push_back('\0');
    sfn.lpstrFilter = fileFilter.c_str();""",
    1,
))

EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.cpp", []).append((
    """std::string show_keyboard(char* title_id, char* prepopulated_text){""",
    """std::string show_keyboard(char* title_id, char* prepopulated_text){
	std::string keyboardTitle = tr_menu_text(title_id == NULL ? "HUD_TITLE" : title_id);""",
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.cpp", []).append((
    """(title_id == NULL ? "HUD_TITLE" : title_id),""",
    """keyboardTitle.c_str(),""",
    1,
))


# Translate HUD overlays and in-game prompts outside the normal menu renderer.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/fuel.cpp", []).append((
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY("PRESS 'E' TO REFUEL");''',
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY((char*)tr("FuelMenu.PressEToRefuel", "PRESS 'E' TO REFUEL").c_str());''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/fuel.cpp", []).append((
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY("PRESS 'S' TO STOP REFUELING");''',
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY((char*)tr("FuelMenu.PressSToStopRefueling", "PRESS 'S' TO STOP REFUELING").c_str());''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/fuel.cpp", []).append((
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY("HOLD LEFT MOUSE BUTTON TO REFUEL");''',
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY((char*)tr("FuelMenu.HoldLeftMouseButtonToRefuel", "HOLD LEFT MOUSE BUTTON TO REFUEL").c_str());''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/airbrake.cpp", []).append((
    '''#include "script.h"''',
    '''#include "script.h"
#include "../io/translation.h"''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/airbrake.cpp", []).append((
    '''			numActualLines++;

			HUD::SET_TEXT_FONT(0);''',
    '''			numActualLines++;

			std::string displayLine = tr_menu_text(airbrakeStatusLines[i]);

			HUD::SET_TEXT_FONT(0);''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/airbrake.cpp", []).append((
    '''airbrakeStatusLines[i].c_str()''',
    '''displayLine.c_str()''',
    2,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/airbrake.cpp", []).append((
    '''std::string travelSpeedLine = "Current Travel Speed: ~HUD_COLOUR_WHITE~" + travelSpeedStr;''',
    '''std::string travelSpeedLine = tr("AirbrakeHelp.CurrentTravelSpeedPrefix", "Current Travel Speed: ") + "~HUD_COLOUR_WHITE~" + tr_menu_text(travelSpeedStr);''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/propplacement.cpp", []).append((
    '''#include "script.h"''',
    '''#include "script.h"
#include "../io/translation.h"''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/propplacement.cpp", []).append((
    '''			numActualLines++;

			HUD::SET_TEXT_FONT(0);''',
    '''			numActualLines++;

			std::string displayLine = tr_menu_text(propPlacerStatusLines.at(i));

			HUD::SET_TEXT_FONT(0);''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/propplacement.cpp", []).append((
    '''propPlacerStatusLines.at(i).c_str()''',
    '''displayLine.c_str()''',
    2,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/propplacement.cpp", []).append((
    '''propPlacerStatusLines.push_back("Current Travel Speed: ~HUD_COLOUR_WHITE~" + pp_travel_speedStr);''',
    '''propPlacerStatusLines.push_back(tr("PropPlacementHelp.CurrentTravelSpeedPrefix", "Current Travel Speed: ") + "~HUD_COLOUR_WHITE~" + tr_menu_text(pp_travel_speedStr));''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/propplacement.cpp", []).append((
    '''propPlacerStatusLines.push_back(std::string("Object Frozen On Exit: ~HUD_COLOUR_WHITE~") + (currentProp.isImmovable ? "Yes" : "No"));''',
    '''propPlacerStatusLines.push_back(tr("PropPlacementHelp.ObjectFrozenOnExitPrefix", "Object Frozen On Exit: ") + "~HUD_COLOUR_WHITE~" + tr(currentProp.isImmovable ? "Common.Yes" : "Common.No", currentProp.isImmovable ? "Yes" : "No"));''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/road_laws.cpp", []).append((
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY("WANTED");''',
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY((char*)tr("RoadLawsMenu.Wanted", "WANTED").c_str());''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/teleportation.cpp", []).append((
    '''		std::string CurrCoordsLines[1];''',
    '''		direction = tr_menu_text(direction);
		std::string CurrCoordsLines[1];''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY(week_to_show_char);''',
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY((char*)tr_menu_text(week_to_show_char).c_str());''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY(month_to_show_char);''',
    '''HUD::ADD_TEXT_COMPONENT_SUBSTRING_KEYBOARD_DISPLAY((char*)tr_menu_text(month_to_show_char).c_str());''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/speed_altitude.cpp", []).append((
    '''ss << "KPH:   " << round((speed * 1.609344) * 2.3);''',
    '''ss << tr("SpeedAltitude.KPHLabel", "KPH") << ":   " << round((speed * 1.609344) * 2.3);''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/speed_altitude.cpp", []).append((
    r'''ss << "\nALT:     " << floor(player_coords.z * 1) / 1;''',
    r'''ss << "\n" << tr("SpeedAltitude.AltitudeLabel", "ALT") << ":     " << floor(player_coords.z * 1) / 1;''',
    2,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/speed_altitude.cpp", []).append((
    '''ss << "MPH:   " << round(speed * 2.3);''',
    '''ss << tr("SpeedAltitude.MPHLabel", "MPH") << ":   " << round(speed * 2.3);''',
    1,
))

EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/io/translation.cpp", []).append((
    '''#include "translation.h"''',
    '''#include "translation.h"
#include <map>''',
    1,
))


# Object Spawner category captions are visible UI; prop.label object names remain English.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).append((
    """item->caption = category;""",
    """item->caption = tr("PropsMenu.Category." + category, category);""",
    1,
))




# Explosion labels belong to Object Spawner's props.cpp, not bodyguards.cpp.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/props.cpp", []).extend([
        ('''\t\treturn "Default";''',
         '''\t\treturn tr("PropsMenu.ExplosionDefault", "Default");''', 1),
        ('''\t\treturn "Molotov";''',
         '''\t\treturn tr("PropsMenu.ExplosionMolotov", "Molotov");''', 1),
        ('''\t\treturn "Water Jet (Short)";''',
         '''\t\treturn tr("PropsMenu.ExplosionWaterJetShort", "Water Jet (Short)");''', 1),
        ('''\t\treturn "Gas Jet (Brief)";''',
         '''\t\treturn tr("PropsMenu.ExplosionGasJetBrief", "Gas Jet (Brief)");''', 1),
        ('''\t\treturn "Water Jet (Tall)";''',
         '''\t\treturn tr("PropsMenu.ExplosionWaterJetTall", "Water Jet (Tall)");''', 1),
        ('''\t\treturn "Gas Jet (Prolonged)";''',
         '''\t\treturn tr("PropsMenu.ExplosionGasJetProlonged", "Gas Jet (Prolonged)");''', 1),
        ('''\t\treturn "Grenade";''',
         '''\t\treturn tr("PropsMenu.ExplosionGrenade", "Grenade");''', 1),
        ('''\t\treturn "Smoke Bomb";''',
         '''\t\treturn tr("PropsMenu.ExplosionSmokeBomb", "Smoke Bomb");''', 1),
        ('''\t\treturn "CS Gas 1";''',
         '''\t\treturn tr("PropsMenu.ExplosionCSGas1", "CS Gas 1");''', 1),
        ('''\t\treturn "CS Gas 2";''',
         '''\t\treturn tr("PropsMenu.ExplosionCSGas2", "CS Gas 2");''', 1),
        ('''\t\treturn "Flare";''',
         '''\t\treturn tr("PropsMenu.ExplosionFlare", "Flare");''', 1),
        ('''\t\treturn "Mine";''',
         '''\t\treturn tr("PropsMenu.ExplosionMine", "Mine");''', 1),
        ('''\t\treturn "Water Jet (Brief)";''',
         '''\t\treturn tr("PropsMenu.ExplosionWaterJetBrief", "Water Jet (Brief)");''', 1),
        ('''\t\treturn "Blimp Explosion";''',
         '''\t\treturn tr("PropsMenu.ExplosionBlimp", "Blimp Explosion");''', 1),
        ('''\t\treturn "Mini Detonation";''',
         '''\t\treturn tr("PropsMenu.ExplosionMiniDetonation", "Mini Detonation");''', 1),
        ('''\t\treturn "Small Fireball With Radius";''',
         '''\t\treturn tr("PropsMenu.ExplosionSmallFireballWithRadius", "Small Fireball With Radius");''', 1),
        ('''\t\treturn "Small Fireball #1";''',
         '''\t\treturn tr("PropsMenu.ExplosionSmallFireball1", "Small Fireball #1");''', 1),
        ('''\t\treturn "Small Fireball #2";''',
         '''\t\treturn tr("PropsMenu.ExplosionSmallFireball2", "Small Fireball #2");''', 1),
        ('''\t\treturn "Small Fireball #3";''',
         '''\t\treturn tr("PropsMenu.ExplosionSmallFireball3", "Small Fireball #3");''', 1),
        ('''\t\treturn "Medium Fireball #1";''',
         '''\t\treturn tr("PropsMenu.ExplosionMediumFireball1", "Medium Fireball #1");''', 1),
        ('''\t\treturn "Medium Fireball #2";''',
         '''\t\treturn tr("PropsMenu.ExplosionMediumFireball2", "Medium Fireball #2");''', 1),
        ('''\t\treturn "Medium Fireball #3";''',
         '''\t\treturn tr("PropsMenu.ExplosionMediumFireball3", "Medium Fireball #3");''', 1),
        ('''\t\treturn "Large Fireball #1";''',
         '''\t\treturn tr("PropsMenu.ExplosionLargeFireball1", "Large Fireball #1");''', 1),
        ('''\t\treturn "Large Fireball #2";''',
         '''\t\treturn tr("PropsMenu.ExplosionLargeFireball2", "Large Fireball #2");''', 1),
        ('''\t\treturn "Large Fireball #3";''',
         '''\t\treturn tr("PropsMenu.ExplosionLargeFireball3", "Large Fireball #3");''', 1),
        ('''\t\treturn "Large Fireball #4";''',
         '''\t\treturn tr("PropsMenu.ExplosionLargeFireball4", "Large Fireball #4");''', 1),
])


# Vehicle stats widget sizing: 16 independent steps from 50% to 200% in 10% increments.
# The selected index is stored in ent_customization.ini and defaults to 100% (index 5).
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.h", []).append((
    '''void draw_vehicle_model_stats_widget(MenuItem<int> choice, float x, float yBelowImage);''',
    '''void draw_vehicle_model_stats_widget(MenuItem<int> choice, float x, float yBelowImage);
extern int vehicleStatsWidgetScaleIndex;''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.cpp", []).extend([
    ('''#include "vehicles.h"''',
     '''#include "vehicles.h"
#include "..\\io\\keyboard.h"''', 1),
    ('''int curr_c_pos = -1;''',
     '''int curr_c_pos = -1;

// 0..15 maps to 0.5x..2.0x; index 5 preserves the current 1.0x widget size.
int vehicleStatsWidgetScaleIndex = 5;''', 1),
    ('''float desiredWidth = 256.0f / (float) screen_w; // Matches draw_ingame_sprite's fixed 256px preview image width, so the two read as one widget.''',
     '''float desiredWidth = (256.0f / (float) screen_w) * (0.5f + (vehicleStatsWidgetScaleIndex * 0.1f)); // Independent widget scale; 1.0x keeps the original calibrated size.''', 1),
])
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    '''const std::vector<std::string> MENU_SCALE_CAPTIONS = captionsOf(MENU_SCALE_OPTIONS);''',
    '''const std::vector<std::string> MENU_SCALE_CAPTIONS = captionsOf(MENU_SCALE_OPTIONS);
// Vehicle stats widget scale is independent of the overall menu scale.
const std::vector<std::string> VEHICLE_STATS_WIDGET_SCALE_CAPTIONS{
    "50%", "60%", "70%", "80%", "90%", "100%", "110%", "120%",
    "130%", "140%", "150%", "160%", "170%", "180%", "190%", "200%"
};''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/misc.h", []).append((
    '''void onchange_misc_menuscale_index(int value, SelectFromListMenuItem* source);''',
    '''void onchange_misc_menuscale_index(int value, SelectFromListMenuItem* source);
void onchange_misc_vehicle_stats_widget_scale_index(int value, SelectFromListMenuItem* source);''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/misc.cpp", []).extend([
    ('''void onchange_misc_menuscale_index(int value, SelectFromListMenuItem* source) {
\tMenuScaleIndex = value;
}''',
     '''void onchange_misc_menuscale_index(int value, SelectFromListMenuItem* source) {
\tMenuScaleIndex = value;
}

void onchange_misc_vehicle_stats_widget_scale_index(int value, SelectFromListMenuItem* source) {
\tvehicleStatsWidgetScaleIndex = value < 0 ? 0 : (value > 15 ? 15 : value);
\twrite_config_ini_file();
}''', 1),
    ('''listItem->value = MenuScaleIndex;
\tmenuItems.push_back(listItem);''',
     '''listItem->value = MenuScaleIndex;
\tmenuItems.push_back(listItem);

\tlistItem = new SelectFromListMenuItem(&VEHICLE_STATS_WIDGET_SCALE_CAPTIONS, onchange_misc_vehicle_stats_widget_scale_index);
\tlistItem->wrap = false;
\tlistItem->caption = tr("MiscMenu.VehicleStatsWidgetScale", "Vehicle Stats Widget Scale");
\tlistItem->value = vehicleStatsWidgetScaleIndex;
\tmenuItems.push_back(listItem);''', 1),
])
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/io/config_io.cpp", []).extend([
    ('''#include "..\\features\\fuel.h"''',
     '''#include "..\\features\\fuel.h"
#include "..\\features\\vehicles.h"''', 1),
    ('''if(notexist){
\t\twrite_text_to_log_file("INI file does not exist.\\nUsing default settings.\\nINI file will be created upon saving in-game.");
\t\treturn;
\t}

\tfor(int a = 0; a < ENTColor::colsVarsNum; a++){''',
     '''if(notexist){
\t\twrite_text_to_log_file("INI file does not exist.\\nUsing default settings.\\nINI file will be created upon saving in-game.");
\t\treturn;
\t}

\tvehicleStatsWidgetScaleIndex = GetPrivateProfileInt("VehicleStats", "WidgetScaleIndex", 5, file);
\tvehicleStatsWidgetScaleIndex = vehicleStatsWidgetScaleIndex < 0 ? 0 : (vehicleStatsWidgetScaleIndex > 15 ? 15 : vehicleStatsWidgetScaleIndex);

\tfor(int a = 0; a < ENTColor::colsVarsNum; a++){''', 1),
    ('''for(int a = 0; a < ENTColor::colsVarsNum; a++){
\t\tfor(int b = 0; b < 4; b++){
\t\t\tWritePrivateProfileString(sectionMenuColor, (ENTColor::colsVarsReverse.at(a) + tmpk[b]).c_str(), std::to_string(ENTColor::colsMenu[a].rgba[b]).c_str(), file);
\t\t}
\t}

\tif(notexist){''',
     '''for(int a = 0; a < ENTColor::colsVarsNum; a++){
\t\tfor(int b = 0; b < 4; b++){
\t\t\tWritePrivateProfileString(sectionMenuColor, (ENTColor::colsVarsReverse.at(a) + tmpk[b]).c_str(), std::to_string(ENTColor::colsMenu[a].rgba[b]).c_str(), file);
\t\t}
\t}
\tWritePrivateProfileString("VehicleStats", "WidgetScaleIndex", std::to_string(vehicleStatsWidgetScaleIndex < 0 ? 0 : (vehicleStatsWidgetScaleIndex > 15 ? 15 : vehicleStatsWidgetScaleIndex)).c_str(), file);

\tif(notexist){''', 1),
])


# Temporary runtime diagnostic for validating vehicle-instance stats against installed upgrades.
# Runs only while the existing vehicle-mod menu per-frame callback is active.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehmodmenu.cpp", []).append((
    """void update_vehicle_stats_mod_menu_widget(){
\tif(!is_vehicle_preview_enabled()) return;""",
    """void update_vehicle_stats_mod_menu_widget(){
\tPed diagnosticPed = PLAYER::PLAYER_PED_ID();
\tif (PED::IS_PED_IN_ANY_VEHICLE(diagnosticPed, 0)) {
\t\tVehicle diagnosticVeh = PED::GET_VEHICLE_PED_IS_USING(diagnosticPed);
\t\tHash diagnosticModel = ENTITY::GET_ENTITY_MODEL(diagnosticVeh);
\t\tfloat diagnosticSpeed = VEHICLE::GET_VEHICLE_ESTIMATED_MAX_SPEED(diagnosticVeh);
\t\tfloat diagnosticAcceleration = VEHICLE::GET_VEHICLE_ACCELERATION(diagnosticVeh);
\t\tfloat diagnosticBraking = VEHICLE::GET_VEHICLE_MAX_BRAKING(diagnosticVeh);
\t\tfloat diagnosticTraction = VEHICLE::GET_VEHICLE_MAX_TRACTION(diagnosticVeh);
\t\tint diagnosticEngine = VEHICLE::GET_VEHICLE_MOD(diagnosticVeh, 11);
\t\tint diagnosticBrakes = VEHICLE::GET_VEHICLE_MOD(diagnosticVeh, 12);
\t\tint diagnosticTransmission = VEHICLE::GET_VEHICLE_MOD(diagnosticVeh, 13);
\t\tint diagnosticSuspension = VEHICLE::GET_VEHICLE_MOD(diagnosticVeh, 15);
\t\tbool diagnosticTurbo = VEHICLE::IS_TOGGLE_MOD_ON(diagnosticVeh, 18);
\t\tstatic bool hasPreviousDiagnostic = false;
\t\tstatic Vehicle previousDiagnosticVeh = 0;
\t\tstatic Hash previousDiagnosticModel = 0;
\t\tstatic float previousDiagnosticSpeed = 0.0f, previousDiagnosticAcceleration = 0.0f;
\t\tstatic float previousDiagnosticBraking = 0.0f, previousDiagnosticTraction = 0.0f;
\t\tstatic int previousDiagnosticEngine = -2, previousDiagnosticBrakes = -2;
\t\tstatic int previousDiagnosticTransmission = -2, previousDiagnosticSuspension = -2;
\t\tstatic bool previousDiagnosticTurbo = false;
\t\t// Capture every standard mod slot as well as toggle mods and wheel variations.
\t\t// This lets one continuous session identify which installed part changed the live stats.
\t\tstd::string diagnosticModSnapshot;
\t\tfor (int modType = 0; modType < 50; ++modType) {
\t\t\tdiagnosticModSnapshot += "|" + std::to_string(modType) + "=" + std::to_string(VEHICLE::GET_VEHICLE_MOD(diagnosticVeh, modType));
\t\t}
\t\tdiagnosticModSnapshot += "|wheelType=" + std::to_string(VEHICLE::GET_VEHICLE_WHEEL_TYPE(diagnosticVeh));
\t\tdiagnosticModSnapshot += "|frontWheelVariation=" + std::to_string(VEHICLE::GET_VEHICLE_MOD_VARIATION(diagnosticVeh, 23) ? 1 : 0);
\t\tdiagnosticModSnapshot += "|rearWheelVariation=" + std::to_string(VEHICLE::GET_VEHICLE_MOD_VARIATION(diagnosticVeh, 24) ? 1 : 0);
\t\tfor (int toggleType : {17, 18, 20, 22}) {
\t\t\tdiagnosticModSnapshot += "|toggle" + std::to_string(toggleType) + "=" + std::to_string(VEHICLE::IS_TOGGLE_MOD_ON(diagnosticVeh, toggleType) ? 1 : 0);
\t\t}
\t\tstatic std::string previousDiagnosticModSnapshot;
\t\tif (!hasPreviousDiagnostic || diagnosticVeh != previousDiagnosticVeh || diagnosticModel != previousDiagnosticModel ||
\t\t\tdiagnosticSpeed != previousDiagnosticSpeed || diagnosticAcceleration != previousDiagnosticAcceleration ||
\t\t\tdiagnosticBraking != previousDiagnosticBraking || diagnosticTraction != previousDiagnosticTraction ||
\t\t\tdiagnosticEngine != previousDiagnosticEngine || diagnosticBrakes != previousDiagnosticBrakes ||
\t\t\tdiagnosticTransmission != previousDiagnosticTransmission || diagnosticSuspension != previousDiagnosticSuspension ||
\t\t\tdiagnosticTurbo != previousDiagnosticTurbo || diagnosticModSnapshot != previousDiagnosticModSnapshot) {
\t\t\twrite_text_to_log_file("VehicleStatsDiag|vehicle=" + std::to_string(diagnosticVeh) +
\t\t\t\t"|model=" + std::to_string(diagnosticModel) +
\t\t\t\t"|speed=" + std::to_string(diagnosticSpeed) +
\t\t\t\t"|acceleration=" + std::to_string(diagnosticAcceleration) +
\t\t\t\t"|braking=" + std::to_string(diagnosticBraking) +
\t\t\t\t"|traction=" + std::to_string(diagnosticTraction) +
\t\t\t\t"|engine=" + std::to_string(diagnosticEngine) +
\t\t\t\t"|brakes=" + std::to_string(diagnosticBrakes) +
\t\t\t\t"|transmission=" + std::to_string(diagnosticTransmission) +
\t\t\t\t"|suspension=" + std::to_string(diagnosticSuspension) +
\t\t\t\t"|turbo=" + std::to_string(diagnosticTurbo ? 1 : 0) +
\t\t\t\t"|mods=" + diagnosticModSnapshot + "\\n");
\t\t\tpreviousDiagnosticVeh = diagnosticVeh;
\t\t\tpreviousDiagnosticModel = diagnosticModel;
\t\t\tpreviousDiagnosticSpeed = diagnosticSpeed;
\t\t\tpreviousDiagnosticAcceleration = diagnosticAcceleration;
\t\t\tpreviousDiagnosticBraking = diagnosticBraking;
\t\t\tpreviousDiagnosticTraction = diagnosticTraction;
\t\t\tpreviousDiagnosticEngine = diagnosticEngine;
\t\t\tpreviousDiagnosticBrakes = diagnosticBrakes;
\t\t\tpreviousDiagnosticTransmission = diagnosticTransmission;
\t\t\tpreviousDiagnosticSuspension = diagnosticSuspension;
\t\t\tpreviousDiagnosticTurbo = diagnosticTurbo;
\t\t\tpreviousDiagnosticModSnapshot = diagnosticModSnapshot;
\t\t\thasPreviousDiagnostic = true;
\t\t}
\t}
\tif(!is_vehicle_preview_enabled()) return;""",
    1,
))


# Neon position labels are concatenated with a translated prefix before rendering,
# so the generic tr_menu_text() caption lookup cannot translate them individually.
# Translate the five position values at their source.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/neonlightsmenu.cpp", []).extend([
    ('''return "Left";''', '''return tr("NeonMenu.Left", "Left");''', 1),
    ('''return "Right";''', '''return tr("NeonMenu.Right", "Right");''', 1),
    ('''return "Front";''', '''return tr("NeonMenu.Front", "Front");''', 1),
    ('''return "Back";''', '''return tr("NeonMenu.Back", "Back");''', 1),
    ('''return "Unknown";''', '''return tr("NeonMenu.Unknown", "Unknown");''', 1),
])



# Localize date-change status text and the numeric vehicle-spawn prompt.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    '''ss << "Date is now: " << get_day_of_game_week() << " ";''',
    '''ss << tr("TimeMenu.CurrentDatePrefix", "Current date: ") << tr_menu_text(get_day_of_game_week()) << " ";''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/time.cpp", []).append((
    '''ss << "Date is now " << get_day_of_game_week() << " ";''',
    '''ss << tr("TimeMenu.CurrentDatePrefix", "Current date: ") << tr_menu_text(get_day_of_game_week()) << " ";''',
    2,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.cpp", []).append((
    '''set_status_text_centre_screen("\\n N: " + veh_to_spawn);''',
    '''set_status_text_centre_screen("\\n " + tr("VehicleMenu.NumberPrefix", "N: ") + veh_to_spawn);''',
    1,
))



# Reuse the existing 161 paint translations for dashboard and trim colour menus.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehmod_interiorcols.cpp", []).append((
    '''item->caption = b.name;''',
    '''item->caption = tr("PaintMenu.ColourId" + std::to_string(b.colorIndex), b.name);''',
    2,
))



# Localize vehicle class names in the custom vehicle statistics widget.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.cpp", []).extend([
    ('''const char* get_class_label(int vehicle_class)''',
     '''std::string get_class_label(int vehicle_class)''', 1),
    ('''\treturn HUD::GET_FILENAME_FOR_AUDIO_CONVERSATION(label.c_str());''',
     '''\tstd::string className = HUD::GET_FILENAME_FOR_AUDIO_CONVERSATION(label.c_str());
\treturn tr("VehicleMenu.VehicleClass" + std::to_string(vehicle_class), className);''',
     1),
])

EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.h", []).append((
    '''const char* get_class_label(int vehicle_class);''',
    '''std::string get_class_label(int vehicle_class);''',
    1,
))



# Keep the skin component label translated at its source, rather than in the
# generic caption map. This prevents the Object Spawner prop named "Earrings"
# from being translated by the shared menu renderer.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/skins.cpp", []).append((
    '''return "Earrings";''',
    '''return tr("SkinsMenu.Earrings", "Earrings");''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/bodyguards.cpp", []).append((
    '''return "Earrings";''',
    '''return tr("SkinsMenu.Earrings", "Earrings");''',
    1,
))



# Read steering lock from the actual CHandlingData block. The pointer offset is
# already used by ENT's fuel code and was cross-checked for Legacy and Enhanced.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/fuel.cpp", []).extend([
    ('''#include <algorithm>''', '''#include <algorithm>
#include <cmath>''', 1),
    ('''int get_fuel_tank_offset()
{
	return 0x960;
}''',
     '''int get_fuel_tank_offset()
{
	return 0x960;
}

float get_vehicle_handling_score(Vehicle vehicle)
{
	uint64_t handlingPtr = GetHandlingPtr(vehicle, get_fuel_tank_offset());
	if (!handlingPtr) return 0.0f;
	// CHandlingData fields: fSteeringLock (0x80) and fTractionCurveLateral (0x98).
	VehicleHandlingScoreData data;
	float steeringLock = *reinterpret_cast<float*>(handlingPtr + 0x80);
	float lateralGrip = *reinterpret_cast<float*>(handlingPtr + 0x98);
	if (!std::isfinite(steeringLock) || !std::isfinite(lateralGrip)) return 0.0f;
	if (steeringLock < 1.0f || steeringLock > 90.0f || lateralGrip <= 0.0f || lateralGrip > 60.0f) return 0.0f;
	float steeringPart = min(100.0f, max(0.0f, steeringLock * 2.0f));
	float lateralPart = min(100.0f, max(0.0f, lateralGrip * 3.333333f));
	return (steeringPart * 0.5f) + (lateralPart * 0.5f);
}''', 1),
])
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/fuel.h", []).extend([
    ('''#pragma once''', '''#pragma once
#include "..\\..\\inc\\types.h"''', 1),
    ('''void fuel();''',
     '''void fuel();
float get_vehicle_handling_score(Vehicle vehicle);''', 1),
])

# Compare the highlighted vehicle against the player's actual current vehicle.
# This is implemented inside ENT's existing vehicle spawner; no external ASI is used.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/vehicles.cpp", []).extend([
    ('''#include "..\\io\\config_io.h"''',
     '''#include "..\\io\\config_io.h"
#include "..\\io\\keyboard.h"
#include <iomanip>
#include <sstream>
#include <cmath>''', 1),
    ('''int curr_c_pos = -1;

// 0..15 maps to 0.5x..2.0x; index 5 preserves the current 1.0x widget size.
int vehicleStatsWidgetScaleIndex = 5;''',
     '''int curr_c_pos = -1;

// 0..15 maps to 0.5x..2.0x; index 5 preserves the current 1.0x widget size.
int vehicleStatsWidgetScaleIndex = 5;

static bool vehicleCompareEnabled = true;
static bool vehicleCompareStateLoaded = false;

static void update_vehicle_compare_toggle(){
	const char* configPath = "Enhanced Native Trainer/ent_customization.ini";
	if(!vehicleCompareStateLoaded){
		vehicleCompareEnabled = GetPrivateProfileInt("VehicleCompare", "Enabled", 1, configPath) != 0;
		vehicleCompareStateLoaded = true;
	}
	if(IsKeyJustUp(VK_TAB)){
		vehicleCompareEnabled = !vehicleCompareEnabled;
		WritePrivateProfileString("VehicleCompare", "Enabled", vehicleCompareEnabled ? "1" : "0", configPath);
	}
}

static void draw_vehicle_compare_text(const std::string& value, float x, float y, float scale, int r, int g, int b, int a){
	HUD::SET_TEXT_FONT(0);
	HUD::SET_TEXT_SCALE(0.0f, scale);
	HUD::SET_TEXT_COLOUR(r, g, b, a);
	HUD::SET_TEXT_OUTLINE();
	HUD::BEGIN_TEXT_COMMAND_DISPLAY_TEXT("STRING");
	HUD::ADD_TEXT_COMPONENT_SUBSTRING_PLAYER_NAME(value.c_str());
	HUD::END_TEXT_COMMAND_DISPLAY_TEXT(x, y, 0);
}

static void draw_vehicle_compare_bar(float x, float y, float width, float height, float percentage, int r, int g, int b){
	float clamped = max(0.0f, min(100.0f, percentage));
	GRAPHICS::DRAW_RECT(x + width * 0.5f, y + height * 0.5f, width, height, 42, 45, 52, 230, 0);
	float fillWidth = width * clamped / 100.0f;
	if(fillWidth > 0.0001f){
		GRAPHICS::DRAW_RECT(x + fillWidth * 0.5f, y + height * 0.5f, fillWidth, height, r, g, b, 245, 0);
	}
}

static std::string vehicle_compare_value(float value, bool isSpeed){
	if(isSpeed){
		return std::to_string((int)std::round(value * 3.6f)) + " км/ч";
	}
	std::ostringstream stream;
	stream << std::fixed << std::setprecision(2) << value;
	return stream.str();
}

struct VehicleHandlingScoreData {
	float steeringLock;
	float lateralGrip;
};

static std::unordered_map<Hash, float> vehicleHandlingScoreCache;

static float calculate_vehicle_handling_score(const VehicleHandlingScoreData& data){
	if(!std::isfinite(data.steeringLock) || !std::isfinite(data.lateralGrip)) return 0.0f;
	if(data.steeringLock < 1.0f || data.steeringLock > 90.0f || data.lateralGrip <= 0.0f || data.lateralGrip > 60.0f) return 0.0f;

	// Estimated steering/cornering score: combines available steering angle
	// with lateral grip. This is a comparative index, not a physical test of
	// steering response; both inputs come from this vehicle's CHandlingData.
	float steeringPart = min(100.0f, max(0.0f, data.steeringLock * 2.0f));
	float lateralPart = min(100.0f, max(0.0f, data.lateralGrip * 3.333333f));
	return (steeringPart * 0.5f) + (lateralPart * 0.5f);
}

static float get_model_handling_score(Hash modelHash){
	auto cached = vehicleHandlingScoreCache.find(modelHash);
	if(cached != vehicleHandlingScoreCache.end()) return cached->second;
	if(!STREAMING::IS_MODEL_IN_CDIMAGE(modelHash) || !STREAMING::IS_MODEL_VALID(modelHash)) return 0.0f;
	if(!STREAMING::HAS_MODEL_LOADED(modelHash)){
		STREAMING::REQUEST_MODEL(modelHash);
		return 0.0f;
	}

	Ped playerPed = PLAYER::PLAYER_PED_ID();
	Vector3 playerCoords = ENTITY::GET_ENTITY_COORDS(playerPed, true);
	Vehicle probe = VEHICLE::CREATE_VEHICLE(modelHash, playerCoords.x, playerCoords.y, playerCoords.z - 1000.0f, 0.0f, false, false, false);
	if(probe == 0){
		STREAMING::SET_MODEL_AS_NO_LONGER_NEEDED(modelHash);
		return 0.0f;
	}
	ENTITY::SET_ENTITY_AS_MISSION_ENTITY(probe, true, true);
	ENTITY::SET_ENTITY_VISIBLE(probe, false, false);
	ENTITY::SET_ENTITY_COLLISION(probe, false, false);
	ENTITY::FREEZE_ENTITY_POSITION(probe, true);
	float score = get_vehicle_handling_score(probe);
	VEHICLE::DELETE_VEHICLE(&probe);
	STREAMING::SET_MODEL_AS_NO_LONGER_NEEDED(modelHash);
	if(score > 0.0f) vehicleHandlingScoreCache[modelHash] = score;
	return score;
}

static std::string vehicle_compare_delta(float delta, bool isSpeed){
	std::string magnitude = vehicle_compare_value(std::fabs(delta), isSpeed);
	if(delta > 0.0001f) return "+" + magnitude;
	if(delta < -0.0001f) return "-" + magnitude;
	return magnitude;
}

static void draw_vehicle_comparison_widget(float x, float yBelowImage,
	float selectedSpeed, float selectedAcceleration, float selectedBraking, float selectedHandling, float selectedTraction,
	float currentSpeed, float currentAcceleration, float currentBraking, float currentHandling, float currentTraction){
	int screen_w, screen_h;
	GRAPHICS::GET_SCREEN_RESOLUTION(&screen_w, &screen_h);
	if(screen_w <= 0 || screen_h <= 0) return;

	const float panelWidth = 420.0f / (float)screen_w;
	const float panelHeight = 0.235f;
	const float panelX = x;
	const float panelY = yBelowImage + (150.0f / (float)screen_h);
	GRAPHICS::DRAW_RECT(panelX + panelWidth * 0.5f, panelY + panelHeight * 0.5f, panelWidth, panelHeight, 10, 12, 16, 225, 0);

	draw_vehicle_compare_text(tr("VehicleMenu.CompareTitle", "Сравнение с текущим автомобилем") + "  TAB",
		panelX + 0.006f, panelY + 0.003f, 0.17f, 245, 245, 245, 255);

	const float rowTop = panelY + 0.029f;
	const float rowHeight = 0.037f;
	const float barX = panelX + 0.008f;
	const float barWidth = panelWidth - 0.016f;
	const float barHeight = 0.0045f;
	const std::string labels[5] = {
		tr("VehicleMenu.StatTopSpeed", "Макс. скорость"),
		tr("VehicleMenu.StatAcceleration", "Разгон"),
		tr("VehicleMenu.StatBraking", "Торможение"),
		tr("VehicleMenu.StatHandling", "Управляемость"),
		tr("VehicleMenu.StatTraction", "Сцепление")
	};
	const float selectedValues[5] = { selectedSpeed, selectedAcceleration, selectedBraking, selectedHandling, selectedTraction };
	const float currentValues[5] = { currentSpeed, currentAcceleration, currentBraking, currentHandling, currentTraction };
	for(int i = 0; i < 5; ++i){
		float rowY = rowTop + (i * rowHeight);
		float delta = selectedValues[i] - currentValues[i];
		bool selectedIsBetter = delta > 0.0001f;
		bool valuesEqual = std::fabs(delta) < 0.0001f;
		int selectedR = valuesEqual ? 190 : (selectedIsBetter ? 80 : 240);
		int selectedG = valuesEqual ? 190 : (selectedIsBetter ? 210 : 80);
		int selectedB = valuesEqual ? 190 : (selectedIsBetter ? 110 : 80);
		std::string selectedText = i == 3 ? vehicle_compare_value(selectedValues[i], false) + "/100" : vehicle_compare_value(selectedValues[i], i == 0);
		std::string deltaText = i == 3 ? vehicle_compare_delta(delta, false) : vehicle_compare_delta(delta, i == 0);
		std::string values = labels[i] + ": " + selectedText + " (" + deltaText + ")";
		draw_vehicle_compare_text(values, panelX + 0.007f, rowY, 0.145f, selectedR, selectedG, selectedB, 255);

		float comparisonMaximum = max(0.0001f, max(selectedValues[i], currentValues[i]));
		float selectedPercent = selectedValues[i] * 100.0f / comparisonMaximum;
		float currentPercent = currentValues[i] * 100.0f / comparisonMaximum;
		draw_vehicle_compare_bar(barX, rowY + 0.020f, barWidth, barHeight, selectedPercent, selectedR, selectedG, selectedB);
		// White tick marks the current vehicle's value on the selected vehicle's bar.
		float markerX = barX + barWidth * max(0.0f, min(100.0f, currentPercent)) / 100.0f;
		GRAPHICS::DRAW_RECT(markerX, rowY + 0.02225f, 0.0012f, 0.012f, 245, 245, 245, 255, 0);
	}
}''', 1),
    ('''void draw_vehicle_model_stats_widget(MenuItem<int> choice, float x, float yBelowImage){
	if(!is_vehicle_preview_enabled()){
		return;
	}''',
     '''void draw_vehicle_model_stats_widget(MenuItem<int> choice, float x, float yBelowImage){
	update_vehicle_compare_toggle();''', 1),
    ('''draw_vehicle_stats_widget(modelHash, stats, boxX, boxY, boxWidth, boxHeight);''',
     '''Ped playerPed = PLAYER::PLAYER_PED_ID();
	Vehicle currentVehicle = 0;
	bool comparisonActive = false;
	if(vehicleCompareEnabled && PED::IS_PED_IN_ANY_VEHICLE(playerPed, 0)){
		currentVehicle = PED::GET_VEHICLE_PED_IS_USING(playerPed);
		if(currentVehicle != 0 && ENTITY::DOES_ENTITY_EXIST(currentVehicle)){
			comparisonActive = ENTITY::GET_ENTITY_MODEL(currentVehicle) != modelHash;
		}
	}

	// Normal preview card is shown on foot, for the current model, or when TAB comparison is off.
	// A different selected model replaces that stats card with the comparison layout.
	if(is_vehicle_preview_enabled() && !comparisonActive){
		draw_vehicle_stats_widget(modelHash, stats, boxX, boxY, boxWidth, boxHeight);
		// Add exact numeric values below the original Rockstar-style stats card.
		// This keeps the familiar photo/card layout while making all five agreed
		// comparison metrics readable in the non-comparison state as well.
		if(screen_w > 0 && screen_h > 0){
			float panelX = x;
			float panelY = yBelowImage + (150.0f / (float)screen_h);
			const float panelWidth = 420.0f / (float)screen_w;
			const float panelHeight = 0.112f;
			GRAPHICS::DRAW_RECT(panelX + panelWidth * 0.5f, panelY + panelHeight * 0.5f, panelWidth, panelHeight, 10, 12, 16, 215, 0);
			const std::string labels[5] = {
				tr("VehicleMenu.StatTopSpeed", "Макс. скорость"),
				tr("VehicleMenu.StatAcceleration", "Разгон"),
				tr("VehicleMenu.StatBraking", "Торможение"),
				tr("VehicleMenu.StatHandling", "Управляемость"),
				tr("VehicleMenu.StatTraction", "Сцепление")
			};
			const float values[5] = {
				estMaxSpeed * 3.6f,
				acceleration,
				braking,
				get_model_handling_score(modelHash),
				traction
			};
			for(int i = 0; i < 5; ++i){
				std::string value = i == 0
					? std::to_string((int)std::round(values[i])) + " км/ч"
					: (i == 3 ? vehicle_compare_value(values[i], false) + "/100" : vehicle_compare_value(values[i], false));
				draw_vehicle_compare_text(labels[i], panelX + 0.007f, panelY + 0.004f + i * 0.021f, 0.135f, 220, 224, 232, 255);
				draw_vehicle_compare_text(value, panelX + panelWidth - 0.075f, panelY + 0.004f + i * 0.021f, 0.135f, 245, 245, 245, 255);
			}
		}
	}

	if(comparisonActive){
		float currentSpeed = VEHICLE::GET_VEHICLE_ESTIMATED_MAX_SPEED(currentVehicle);
		float currentAcceleration = VEHICLE::GET_VEHICLE_ACCELERATION(currentVehicle);
		float currentBraking = VEHICLE::GET_VEHICLE_MAX_BRAKING(currentVehicle);
		float currentTraction = VEHICLE::GET_VEHICLE_MAX_TRACTION(currentVehicle);
		float selectedHandling = get_model_handling_score(modelHash);
		float currentHandling = get_vehicle_handling_score(currentVehicle);
		draw_vehicle_comparison_widget(x, yBelowImage,
			estMaxSpeed, acceleration, braking, selectedHandling, traction,
			currentSpeed, currentAcceleration, currentBraking, currentHandling, currentTraction);
	}''', 1),
])

# The comparison panel must remain available for models without a preview image.
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/ui_support/menu_functions.h", []).append((
    '''\t\t\tif(image != NULL){
\t\t\t\tint screen_w, screen_h;
\t\t\t\tGRAPHICS::GET_SCREEN_RESOLUTION(&screen_w, &screen_h);

\t\t\t\tfloat lineXPx = (35.0f + 350.0f + 8.0f) * uiScale;
\t\t\t\tfloat lineXGame = lineXPx / (float) screen_w;
\t\t\t\tfloat lineYGame = activeLineY / (float) screen_h;

\t\t\t\t// Only the anchor position tracks the resized menu box edge via lineXGame above. The preview image itself stays a fixed size regardless of Menu Scale.
\t\t\t\tdraw_ingame_sprite(image, lineXGame, lineYGame, 256, 128);

\t\t\t\tif(params.imageStatsProvider != NULL){
\t\t\t\t\tfloat imageHeightGame = 128.0f / (float) screen_h;
\t\t\t\t\tfloat widgetGapGame = (90.0f * uiScale) / (float) screen_h; // Generous margin - the stats widget's exact top position vs. the scaleform's own internal canvas is an empirical fit (see compute_stats_widget_box), so this gap absorbs any residual slack rather than risking overlap with the preview image above it.
\t\t\t\t\t// Use the item at currentSelectionIndex (matches what lineImageProvider was just given), not the "choice" variable below - that's only assigned after this redraw block, on confirm/navigation, and would be stale or NULL here.
\t\t\t\t\tparams.imageStatsProvider(*params.items[currentSelectionIndex], lineXGame, lineYGame + imageHeightGame + widgetGapGame);
\t\t\t\t}
\t\t\t}''',
    '''\t\t\tint screen_w, screen_h;
\t\t\tGRAPHICS::GET_SCREEN_RESOLUTION(&screen_w, &screen_h);
\t\t\tfloat lineXPx = (35.0f + 350.0f + 8.0f) * uiScale;
\t\t\tfloat lineXGame = lineXPx / (float) screen_w;
\t\t\tfloat lineYGame = activeLineY / (float) screen_h;

\t\t\tif(image != NULL){
\t\t\t\t// Only the anchor position tracks the resized menu box edge via lineXGame above. The preview image itself stays a fixed size regardless of Menu Scale.
\t\t\t\tdraw_ingame_sprite(image, lineXGame, lineYGame, 256, 128);
\t\t\t}

\t\t\tif(params.imageStatsProvider != NULL && currentSelectionIndex >= 0 && currentSelectionIndex < (int)params.items.size()){
\t\t\t\tfloat imageHeightGame = 128.0f / (float) screen_h;
\t\t\t\tfloat widgetGapGame = (90.0f * uiScale) / (float) screen_h;
\t\t\t\t// The vehicle stats/comparison panel is useful even when no preview texture exists for the selected model.
\t\t\t\tparams.imageStatsProvider(*params.items[currentSelectionIndex], lineXGame, lineYGame + imageHeightGame + widgetGapGame);
\t\t\t}''',
    1,
))


for _relative, _items in EXTRA_PATCHES.items():
    PATCHES.setdefault(_relative, []).extend(_items)

def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply_localization.py PATH_TO_ENT_SOURCE")
    root = Path(sys.argv[1]).resolve()
    total = 0

    for relative, replacements in PATCHES.items():
        path = root / relative
        if not path.is_file():
            raise SystemExit(f"Required source file not found: {path}")
        original = path.read_text(encoding="utf-8-sig")
        updated = original
        file_count = 0

        for old, new, expected in replacements:
            found = updated.count(old)
            if found != expected:
                raise SystemExit(
                    f"{relative}: expected {expected} match(es) for {old!r}, found {found}. "
                    "Upstream source changed; refusing a partial or unsafe patch."
                )
            updated = updated.replace(old, new)
            file_count += found

        # Source files live in different directories, so the include path must
        # be relative to the file being patched. The translation header itself
        # already declares tr_menu_text and must not include itself.
        if relative == "EnhancedNativeTrainer/vehicle_weapons.cpp":
            include = '#include "src/io/translation.h"'
        elif relative.startswith(("EnhancedNativeTrainer/src/features/", "EnhancedNativeTrainer/src/ui_support/")):
            include = '#include "../io/translation.h"'
        else:
            include = None

        if include and include not in updated:
            first_include_end = updated.find("\n", updated.find("#include"))
            if first_include_end < 0:
                raise SystemExit(f"{relative}: could not find include block")
            updated = updated[:first_include_end + 1] + include + "\n" + updated[first_include_end + 1:]

        if updated != original:
            path.write_text(updated, encoding="utf-8")
        total += file_count
        print(f"Patched {relative}: {file_count} localization change(s)")

    # Verify the upstream prop catalog, but localize only its categories.
    props_path = root / "EnhancedNativeTrainer/src/datasets/data_props.h"
    if not props_path.is_file():
        raise SystemExit(f"Required prop catalog not found: {props_path}")
    props_text = props_path.read_text(encoding="utf-8-sig")
    props = re.findall(
        r'\{\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*"([^"]+)"\s*\}',
        props_text,
    )
    if not props:
        raise SystemExit("Prop catalog is empty or its format has changed.")

    translation_path = Path(__file__).resolve().parents[1] / "translation.ini"
    if not translation_path.is_file():
        raise SystemExit(f"translation.ini not found: {translation_path}")
    translation_text = translation_path.read_text(encoding="utf-8-sig")
    prop_entries = [line for line in translation_text.splitlines() if line.startswith("PropsMenu.Prop.")]
    if prop_entries:
        raise SystemExit(
            f"Object Spawner prop-name translations must be omitted; found {len(prop_entries)} PropsMenu.Prop.* entries."
        )

    categories = {category for _, _, category in props}
    category_keys = set(re.findall(r"^(PropsMenu\.Category\.[^=]+)=", translation_text, re.MULTILINE))
    missing_categories = sorted(f"PropsMenu.Category.{category}" for category in categories if f"PropsMenu.Category.{category}" not in category_keys)
    if missing_categories:
        raise SystemExit("Missing prop category translations: " + ", ".join(missing_categories))

    print(
        f"Prop catalog category check passed: {len(props)} models, "
        f"{len(categories)} categories; object names remain English."
    )

    print(f"Localization patch completed: {total} source replacements.")
    print("Teleport destination names now go through tr() and are auto-added to translation.ini when shown.")

if __name__ == "__main__":
    main()
