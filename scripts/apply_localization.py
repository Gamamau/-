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
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/script.cpp", []).append((
    '''\t\t{"Prison Break", NULL, NULL, false, STANDARD, onconfirm_player_prison},''',
    '''\t\t{tr("MainMenu.PrisonBreak", "Prison Break"), NULL, NULL, false, STANDARD, onconfirm_player_prison},''',
    1,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/misc.cpp", []).append((
    '''\t\t{"No Police Scanner", &featurePoliceScanner, NULL, true},''',
    '''\t\t{tr("MiscMenu.NoPoliceScanner", "No Police Scanner"), &featurePoliceScanner, NULL, true},''',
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

        include = '#include "../io/translation.h"'
        if include not in updated and relative != "EnhancedNativeTrainer/src/io/translation.cpp":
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
