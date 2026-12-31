project(
    'Cuarzo',
    'c', 'cpp',
    version : '0.1.0',
    meson_version: '>= 0.60.0',
    default_options: [
        'warning_level=2',
        'cpp_std=c++20'
    ]
)

crystals_op     = get_option('with_crystals')
firmament_op    = get_option('with_firmament')
shelf_op        = get_option('with_shelf')
desk_op         = get_option('with_desk')
qtcuarzo_op     = get_option('with_qtcuarzo')
appmenu_op      = get_option('with_appmenu')
portal_op       = get_option('with_portal')
doorman_op      = get_option('with_doorman')
settings_op     = get_option('with_settings')
gazette_op      = get_option('with_gazette')
text_input_op   = get_option('with_text_input')
launchpad_op    = get_option('with_launchpad')
levels_pro_op   = get_option('with_levels_pro')
audiobox_op     = get_option('with_audiobox')
retina_op       = get_option('with_retina')
calendar_op     = get_option('with_calendar')
contacts_op     = get_option('with_contacts')
reminders_op    = get_option('with_reminders')
mail_op         = get_option('with_mail')
voyager_op      = get_option('with_voyager')
webkit_op       = get_option('with_webkit') or voyager_op or mail_op
settings_lib_op = settings_op or crystals_op or text_input_op
taskd_op        = get_option('with_taskd') or calendar_op or contacts_op or reminders_op or mail_op or voyager_op
services_op     = get_option('with_services') or firmament_op or settings_op or gazette_op or calendar_op or contacts_op or reminders_op or mail_op or voyager_op
marco_op        = get_option('with_marco') or firmament_op or shelf_op or desk_op or doorman_op or settings_op or gazette_op or text_input_op or launchpad_op or levels_pro_op or retina_op or calendar_op or contacts_op or reminders_op or mail_op or voyager_op
heaven_op       = get_option('with_heaven') or marco_op or firmament_op or settings_op or desk_op or qtcuarzo_op or levels_pro_op or retina_op or calendar_op or contacts_op or reminders_op or mail_op or voyager_op
kay_op          = get_option('with_kay') or marco_op or audiobox_op or webkit_op
yoga_op         = get_option('with_yoga') or kay_op
asset_broker_op = get_option('with_asset_broker') or shelf_op or desk_op or firmament_op or gazette_op or launchpad_op or kay_op
xdgkit_op       = get_option('with_xdgkit') or marco_op or doorman_op or asset_broker_op
louvre_op       = get_option('with_louvre') or crystals_op
srm_op          = get_option('with_srm') or louvre_op
ream_op         = get_option('with_ream') or srm_op or kay_op or asset_broker_op
core_op         = get_option('with_core') or ream_op or xdgkit_op or heaven_op or portal_op or services_op or taskd_op or settings_lib_op
skia_op         = get_option('with_skia') or core_op
protocols_op    = get_option('with_protocols') or louvre_op or marco_op or portal_op or qtcuarzo_op
icon_theme_op   = get_option('with_icon_theme')

# A clone made before they were added doesn't have them
fs = import('fs')

if (webkit_op and not fs.exists('subprojects/cz-webkit/meson.build')) or (voyager_op and not fs.exists('subprojects/cz-voyager/meson.build'))
    error('Mail and Voyager (the web browser) need WebKit\'s sources, and Voyager its own. Get them with "git submodule update --init subprojects/cz-webkit subprojects/cz-voyager", or build without them: -Dwith_mail=false -Dwith_voyager=false -Dwith_webkit=false')
endif

if protocols_op
    cz_protocols_proj = subproject('cz-protocols')
endif

if skia_op
    cz_skia_proj     = subproject('cz-skia')
endif

if core_op
    cz_core_proj     = subproject('cz-core')
endif

if heaven_op
    cz_heaven_proj   = subproject('cz-heaven')
endif

if xdgkit_op
    cz_xdgkit_proj   = subproject('cz-xdgkit')
endif

if services_op
    cz_services_proj = subproject('cz-services')
endif 

if taskd_op
    cz_taskd_proj    = subproject('cz-taskd')
endif

if ream_op
    cz_ream_proj     = subproject('cz-ream')
endif

if srm_op
    cz_srm_proj      = subproject('cz-srm')
endif

if asset_broker_op
    cz_asset_broker_proj = subproject('cz-asset-broker')
endif

if louvre_op
    cz_louvre_proj   = subproject('cz-louvre')
endif

if yoga_op
    cz_yoga_proj     = subproject('cz-yoga')
endif

if icon_theme_op
    cz_icon_theme_proj = subproject('cz-icon-theme')
endif

# Before Kay, which builds its web view if it finds WebKit
if webkit_op
    cz_webkit_proj   = subproject('cz-webkit')
endif

if kay_op
    cz_kay_proj      = subproject('cz-kay')
endif

if marco_op
    cz_marco_proj    = subproject('cz-marco')
endif

# Without with_settings, only its library: the settings files, which Crystals and Text Input read
if settings_lib_op
    cz_settings_proj = subproject('cz-settings')
endif

if crystals_op
    cz_crystals_proj = subproject('cz-crystals')
endif

if firmament_op
    cz_firmament_proj = subproject('cz-firmament')
endif

if shelf_op
    cz_shelf_proj    = subproject('cz-shelf')
endif

if desk_op
    cz_desk_proj     = subproject('cz-desk')
endif

if qtcuarzo_op
    cz_qtcuarzo_proj = subproject('cz-qtcuarzo')
endif

if appmenu_op
    cz_appmenu_proj  = subproject('cz-appmenu')
endif

if portal_op
    cz_portal_proj   = subproject('cz-portal')
endif

if doorman_op
    cz_doorman_proj  = subproject('cz-doorman')
endif

if gazette_op
    cz_gazette_proj  = subproject('cz-gazette')
endif

if text_input_op
    cz_text_input_proj = subproject('cz-text-input')
endif

if launchpad_op
    cz_launchpad_proj = subproject('cz-launchpad')
endif

if levels_pro_op
    cz_levels_pro_proj = subproject('cz-levels-pro')
endif

if audiobox_op
    cz_audiobox_proj = subproject('cz-audiobox')
endif

if retina_op
    cz_retina_proj   = subproject('cz-retina')
endif

if calendar_op
    cz_calendar_proj = subproject('cz-calendar')
endif

if contacts_op
    cz_contacts_proj = subproject('cz-contacts')
endif

if reminders_op
    cz_reminders_proj = subproject('cz-reminders')
endif

if mail_op
    cz_mail_proj = subproject('cz-mail')
endif

if voyager_op
    cz_voyager_proj = subproject('cz-voyager')
endif

# Documentation of every library (one site, each library a module): `meson compile docs`
doxygen = find_program('doxygen', required: false)

if doxygen.found()
    run_target('docs',
        command: [files('doxygen/gen-docs.sh'), meson.current_build_dir() / 'docs'])
endif
