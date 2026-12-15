def ik(d,cls=''):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I={
'fanousek':'<circle cx="12" cy="13" r="6"/><path d="M5 9.5c1-3 4-4.5 7-4.5s6 1.5 7 4.5H5z"/><path d="M15 5l2-3"/><circle cx="10" cy="13" r=".6"/><circle cx="14" cy="13" r=".6"/><path d="M10 16c1 .8 3 .8 4 0"/>',
'deti':'<path d="M12 3l6 7-6 11-6-11z"/><path d="M6 10h12M12 3v18"/>',
'akce':'<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
'architektura':'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
'plodiny':'<path d="M12 21V8"/><path d="M12 8c-3 0-4-3-4-5 3 0 4 2 4 5zM12 8c3 0 4-3 4-5-3 0-4 2-4 5zM12 13c-3 0-4-3-4-5 3 0 4 2 4 5zM12 13c3 0 4-3 4-5-3 0-4 2-4 5zM12 18c-3 0-4-3-4-5 3 0 4 2 4 5zM12 18c3 0 4-3 4-5-3 0-4 2-4 5z"/>',
'stavba':'<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 9.7h18M3 14.3h18M9 5v4.7M15 5v4.7M6 9.7v4.6M12 9.7v4.6M18 9.7v4.6M9 14.3V19M15 14.3V19"/>',
'remesla':'<path d="M14 4l6 6-3 3-6-6z"/><path d="M11 7l-8 8 3 3 8-8"/>',
'vinohrad':'<circle cx="9" cy="10" r="2.2"/><circle cx="14" cy="10" r="2.2"/><circle cx="11.5" cy="14" r="2.2"/><circle cx="7" cy="14" r="2.2"/><circle cx="16" cy="14" r="2.2"/><circle cx="11.5" cy="18" r="2.2"/><path d="M11.5 7.8V3M11.5 4c1.5-1 3.5-1 5 0"/>',
'zvirata':'<path d="M4 14c0-4 3-7 7-7 2 0 3-2 5-2 1.5 0 3 1 3 2.5L21 9l-2.5.5C18 14 15 18 10 18H5"/><path d="M8 18l-1 3M12 18l1 3"/><circle cx="16.5" cy="7.5" r=".6"/>',
'detektiv':'<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5L20 20"/>',
'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
'historie':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
'vystava':'<rect x="3" y="4" width="18" height="13" rx="1"/><path d="M3 14l5-4 4 3 3-2 6 4"/><path d="M8 21h8M12 17v4"/>',
}
