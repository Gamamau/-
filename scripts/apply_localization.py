#!/usr/bin/env python3
"""Wire remaining hard-coded ENT menu labels into the existing tr() system.

The script intentionally patches only exact, reviewed source fragments. It exits
with an error if upstream code no longer matches the expected version.
"""
from pathlib import Path
import sys

PATCHES = {
    "EnhancedNativeTrainer/src/features/misc.cpp": [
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
        ('const std::string caption = "Miscellaneous Options";',
         'const std::string caption = tr("MiscMenu.MiscellaneousOptions", "Miscellaneous Options");', 1),
    ],
    "EnhancedNativeTrainer/src/features/airbrake.cpp": [
        ('const std::string caption = "Airbrake Mode";',
         'const std::string caption = tr("MiscMenu.AirbrakeMode", "Airbrake Mode");', 1),
    ],
    "EnhancedNativeTrainer/src/features/script.cpp": [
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
        ('const std::string caption = "Peds Don\'t Like Weapons Options";',
         'const std::string caption = tr("WeaponMenu.PedsDontLikeWeaponsOptions", "Peds Don\'t Like Weapons Options");', 1),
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

        include = '#include "../io/translation.h"'
        if include not in updated:
            first_include_end = updated.find("\n", updated.find("#include"))
            if first_include_end < 0:
                raise SystemExit(f"{relative}: could not find include block")
            updated = updated[:first_include_end + 1] + include + "\n" + updated[first_include_end + 1:]

        if updated != original:
            path.write_text(updated, encoding="utf-8")
        total += file_count
        print(f"Patched {relative}: {file_count} localization change(s)")

    print(f"Localization patch completed: {total} source replacements.")
    print("Teleport destination names now go through tr() and are auto-added to translation.ini when shown.")

if __name__ == "__main__":
    main()
