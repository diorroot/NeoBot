{ pkgs }: {
  deps = [
    pkgs.lsof
    pkgs.python313Packages.uvicorn
    pkgs.python311
    pkgs.python311Packages.telethon
    pkgs.python311Packages.aiohttp
  ];
}
