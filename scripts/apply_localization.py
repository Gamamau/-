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
		{"Yes", "Common.Yes"},
		{"No", "Common.No"},
		{"Simple", "WorldMenu.Simple"},
		{"Advanced", "WorldMenu.Advanced"},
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
		{"Earrings", "SkinsMenu.Earrings"},
		{"Available Textures", "SkinsMenu.AvailableTextures"},
		{"Available Drawables", "SkinsMenu.AvailableDrawables"},
		{"Skin Details", "SkinsMenu.SkinDetails"},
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
		{"Sun", "TimeMenu.DaySun"},
		{"Mon", "TimeMenu.DayMon"},
		{"Tue", "TimeMenu.DayTue"},
		{"Wed", "TimeMenu.DayWed"},
		{"Thu", "TimeMenu.DayThu"},
		{"Fri", "TimeMenu.DayFri"},
		{"Sat", "TimeMenu.DaySat"},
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
		{"Player Skins", "BodyguardMenu.PlayerSkins"},
		{"NPC Skins", "BodyguardMenu.NPCSkins"},
		{"Online Skins", "BodyguardMenu.OnlineSkins"},
		{"Bodyguard Skins", "BodyguardMenu.BodyguardSkins"},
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
		{"\"WEAPON_UNARMED\"", "WeaponMenu.WeaponUnarmed"},
		{"\"WEAPON_NIGHTSTICK\"", "WeaponMenu.WeaponNightstick"},
		{"\"WEAPON_FLASHLIGHT\"", "WeaponMenu.WeaponFlashlight"},
		{"\"WEAPON_KNIFE\"", "WeaponMenu.WeaponKnife"},
		{"\"WEAPON_DAGGER\"", "WeaponMenu.WeaponDagger"},
		{"\"WEAPON_HAMMER\"", "WeaponMenu.WeaponHammer"},
		{"\"WEAPON_BAT\"", "WeaponMenu.WeaponBat"},
		{"\"WEAPON_GOLFCLUB\"", "WeaponMenu.WeaponGolfclub"},
		{"\"WEAPON_CROWBAR\"", "WeaponMenu.WeaponCrowbar"},
		{"\"WEAPON_POOLCUE\"", "WeaponMenu.WeaponPoolcue"},
		{"\"WEAPON_WRENCH\"", "WeaponMenu.WeaponWrench"},
		{"\"WEAPON_MACHETE\"", "WeaponMenu.WeaponMachete"},
		{"\"WEAPON_BOTTLE\"", "WeaponMenu.WeaponBottle"},
		{"\"WEAPON_PISTOL\"", "WeaponMenu.WeaponPistol"},
		{"\"WEAPON_APPISTOL\"", "WeaponMenu.WeaponAppistol"},
		{"\"WEAPON_REVOLVER\"", "WeaponMenu.WeaponRevolver"},
		{"\"WEAPON_STUNGUN\"", "WeaponMenu.WeaponStungun"},
		{"\"WEAPON_FLAREGUN\"", "WeaponMenu.WeaponFlaregun"},
		{"\"WEAPON_MACHINEPISTOL\"", "WeaponMenu.WeaponMachinepistol"},
		{"\"WEAPON_MARKSMANPISTOL\"", "WeaponMenu.WeaponMarksmanspistol"},
		{"\"WEAPON_MINISMG\"", "WeaponMenu.WeaponMinismg"},
		{"\"WEAPON_ASSAULTSMG\"", "WeaponMenu.WeaponAssaultsmg"},
		{"\"WEAPON_ASSAULTRIFLE\"", "WeaponMenu.WeaponAssaultrifle"},
		{"\"WEAPON_CARBINERIFLE\"", "WeaponMenu.WeaponCarbinerifle"},
		{"\"WEAPON_ADVANCEDRIFLE\"", "WeaponMenu.WeaponAdvancedrifle"},
		{"\"WEAPON_COMPACTRIFLE\"", "WeaponMenu.WeaponCompactrifle"},
		{"\"WEAPON_HEAVYSHOTGUN\"", "WeaponMenu.WeaponHeavyshotgun"},
		{"\"WEAPON_DBSHOTGUN\"", "WeaponMenu.WeaponDbshotgun"},
		{"\"WEAPON_AUTOSHOTGUN\"", "WeaponMenu.WeaponAutoshotgun"},
		{"\"WEAPON_MUSKET\"", "WeaponMenu.WeaponMusket"},
		{"\"WEAPON_SAWNOFFSHOTGUN\"", "WeaponMenu.WeaponSawnoffshotgun"},
		{"\"WEAPON_COMBATMG\"", "WeaponMenu.WeaponCombatmg"},
		{"\"WEAPON_MINIGUN\"", "WeaponMenu.WeaponMinigun"},
		{"\"WEAPON_GUSENBERG\"", "WeaponMenu.WeaponGusenberg"},
		{"\"WEAPON_SNIPERRIFLE\"", "WeaponMenu.WeaponSniperrifle"},
		{"\"WEAPON_HEAVYSNIPER\"", "WeaponMenu.WeaponHeavysniper"},
		{"\"WEAPON_GRENADELAUNCHER\"", "WeaponMenu.WeaponGrenadelauncher"},
		{"\"WEAPON_GRENADELAUNCHER_SMOKE\"", "WeaponMenu.WeaponGrenadelauncherSmoke"},
		{"\"WEAPON_RPG\"", "WeaponMenu.WeaponRpg"},
		{"\"WEAPON_HOMINGLAUNCHER\"", "WeaponMenu.WeaponHominglauncher"},
		{"\"WEAPON_COMPACTLAUNCHER\"", "WeaponMenu.WeaponCompactlauncher"},
		{"\"WEAPON_RAILGUN\"", "WeaponMenu.WeaponRailgun"},
		{"\"WEAPON_FIREWORK\"", "WeaponMenu.WeaponFirework"},
		{"\"WEAPON_RAYPISTOL\"", "WeaponMenu.WeaponRaypistol"},
		{"\"WEAPON_RAYCARBINE\"", "WeaponMenu.WeaponRaycarbine"},
		{"\"WEAPON_RAYMINIGUN\"", "WeaponMenu.WeaponRayminigun"},
		{"\"WEAPON_GRENADE\"", "WeaponMenu.WeaponGrenade"},
		{"\"WEAPON_MOLOTOV\"", "WeaponMenu.WeaponMolotov"},
		{"\"VEHICLE_WEAPON_PLAYER_BULLET\"", "WeaponMenu.VehicleWeaponPlayerBullet"},
		{"\"VEHICLE_WEAPON_PLAYER_LAZER\"", "WeaponMenu.VehicleWeaponPlayerLazer"},
		{"\"VEHICLE_WEAPON_MINE\"", "WeaponMenu.VehicleWeaponMine"},
		{"\"VEHICLE_WEAPON_MINE_KINETIC\"", "WeaponMenu.VehicleWeaponMineKinetic"},
		{"\"VEHICLE_WEAPON_MINE_EMP\"", "WeaponMenu.VehicleWeaponMineEmp"},
		{"\"VEHICLE_WEAPON_MINE_SPIKE\"", "WeaponMenu.VehicleWeaponMineSpike"},
		{"\"VEHICLE_WEAPON_MINE_SLICK\"", "WeaponMenu.VehicleWeaponMineSlick"},
		{"\"VEHICLE_WEAPON_MINE_TAR\"", "WeaponMenu.VehicleWeaponMineTar"},
		{"\"WEAPON_PROXMINE\"", "WeaponMenu.WeaponProxmine"},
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
    '''ss << "\nALT:     " << floor(player_coords.z * 1) / 1;''',
    '''ss << "\n" << tr("SpeedAltitude.AltitudeLabel", "ALT") << ":     " << floor(player_coords.z * 1) / 1;''',
    2,
))
EXTRA_PATCHES.setdefault("EnhancedNativeTrainer/src/features/speed_altitude.cpp", []).append((
    '''ss << "MPH:   " << round(speed * 2.3);''',
    '''ss << tr("SpeedAltitude.MPHLabel", "MPH") << ":   " << round(speed * 2.3);''',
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
