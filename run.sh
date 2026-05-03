#!/usr/bin/env bash
export LD_LIBRARY_PATH="/nix/store/ab3753m6i7isgvzphlar0a8xb84gl96i-gcc-15.2.0-lib/lib:/nix/store/2kdz3m7ic8w226pcvkz1dlg169v91p6a-zlib-1.3.2/lib:$LD_LIBRARY_PATH"
cd /home/amine/univ/TP1
./venv/bin/streamlit run app.py "$@"