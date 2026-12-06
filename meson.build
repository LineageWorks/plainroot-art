project(
  'plainroot-art',
  version: '4.0.0',
  license: 'CC-BY-SA-4.0',
  meson_version: '>=0.60.0',
)
data = get_option('datadir')
install_data('LICENSE', install_dir: data / 'licenses' / 'plainroot-art')
if get_option('icon_themes')
  foreach theme : ['Plainroot-Light', 'Plainroot-Dark']
    install_subdir('icons/' + theme, install_dir: data / 'icons')
  endforeach
endif
if get_option('cursor_sources')
  install_subdir('cursors/oreo', install_dir: data / 'plainroot-art' / 'cursors')
endif
if get_option('wallpapers')
  install_subdir('wallpaper-originals/os', install_dir: data / 'backgrounds' / 'plainroot')
  install_subdir('wallpaper-originals/de', install_dir: data / 'backgrounds' / 'plainroot')
endif
if get_option('branding')
  install_subdir('branding', install_dir: data / 'plainroot-art')
endif
if get_option('games')
  foreach game : ['snake', 'blocks']
    install_subdir('games/' + game, install_dir: data / 'plainroot-art' / 'games')
  endforeach
  install_subdir('games/relay', install_dir: data / 'plainroot-art' / 'games', exclude_directories: ['history'])
  install_subdir('games/breaker/approved', install_dir: data / 'plainroot-art' / 'games' / 'breaker')
endif
if get_option('development_assets')
  install_subdir('games/dascapital', install_dir: data / 'plainroot-art' / 'games')
  install_subdir('games/relay/history', install_dir: data / 'plainroot-art' / 'games' / 'relay')
  install_subdir('games/breaker/drafts', install_dir: data / 'plainroot-art' / 'games' / 'breaker')
endif
if get_option('source_artwork')
  install_subdir('master', install_dir: data / 'plainroot-art')
  install_subdir('applications', install_dir: data / 'plainroot-art')
  install_data('plainroot-art.svg', install_dir: data / 'plainroot-art')
endif
install_data('IDENTITY.md', 'ASSET-MANIFEST.json', 'CREDITS.md', install_dir: data / 'plainroot-art')

if get_option('plugins')
  foreach plugin : ['weather', 'clock', 'player']
    install_subdir('plugins/' + plugin, install_dir: data / 'plainroot-art' / 'plugins', exclude_files: plugin == 'weather' ? ['plainroot-weather.desktop'] : [], exclude_directories: plugin == 'weather' ? ['reference'] : ['reference', 'future'])
  endforeach
  install_subdir('plugins/localization', install_dir: data / 'plainroot-art' / 'plugins')
  install_data('plugins/LOCALIZATION.md', install_dir: data / 'plainroot-art' / 'plugins')
endif

if get_option('streaming')
  install_subdir('streaming/obs-studio', install_dir: data / 'plainroot-art' / 'streaming')
endif

if get_option('branding')
  install_subdir('shell', install_dir: data / 'plainroot-art')
endif
