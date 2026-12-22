Name:           cmake
Version:        3.31.6
Release:        1
AutoReqProv:    no
Summary:        Cross-platform make system
License:        BSD-3-Clause
URL:            https://cmake.org/
Source0:        https://github.com/Kitware/CMake/releases/download/v3.31.6/cmake-3.31.6.tar.gz
BuildRequires:  cc cmake ninja

%description
CMake is an extensible, open-source system that manages the build process in
an operating system and compiler independent manner.  It generates native
makefiles and workspaces for the compilers and IDEs of the user's choice.

%prep
%setup -n cmake-3.31.6

%build
cmake -G Ninja -B build -S . \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_C_COMPILER=%{__cc} \
  -DCMAKE_CXX_COMPILER=%{__cxx} \
  -DCMAKE_C_FLAGS="-O2 -g0" \
  -DCMAKE_CXX_FLAGS="-O2 -g0" \
  -DCMAKE_USE_OPENSSL=OFF \
  -DBUILD_TESTING=OFF
cmake --build build --parallel %{?jobs}

%install
DESTDIR=%{buildroot} cmake --install build

%files
/usr/bin/cmake
/usr/bin/cpack
/usr/bin/ctest
/usr/doc/cmake-3.31
/usr/share/aclocal/cmake.m4
/usr/share/bash-completion/completions/cmake
/usr/share/bash-completion/completions/cpack
/usr/share/bash-completion/completions/ctest
/usr/share/cmake-3.31
/usr/share/emacs/site-lisp/cmake-mode.el
/usr/share/vim/vimfiles/indent/cmake.vim
/usr/share/vim/vimfiles/syntax/cmake.vim
