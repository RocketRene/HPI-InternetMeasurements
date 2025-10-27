{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = with pkgs; [
    python312
    python312Packages.numpy
    python312Packages.seaborn
    python312Packages.jupyter-core
    python312Packages.jupyter
    python312Packages.jupyterlab
    uv
    stdenv.cc.cc.lib
    typst
    traceroute
    unixtools.ping
    curl
    angle-grinder
  ];

  shellHook = ''
    export LD_LIBRARY_PATH="${pkgs.stdenv.cc.cc.lib}/lib:$LD_LIBRARY_PATH"
  '';
}
