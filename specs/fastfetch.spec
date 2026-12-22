Name:           fastfetch
Version:        2.73.1
Release:        1
AutoReqProv:    no
Summary:        Fast neofetch-like system information tool
License:        MIT
URL:            https://github.com/fastfetch-cli/fastfetch
Source0:        https://github.com/fastfetch-cli/fastfetch/archive/refs/tags/2.73.1.tar.gz
BuildRequires:  cc cmake ninja pkgconf

%description
fastfetch is a fast, feature-rich system information tool written in C.
This build is statically linked against the libraries available in the
chroot (zlib, lua) and enables dlopen-based detection at runtime.

%prep
%setup -n fastfetch-2.73.1

%build
cmake -G Ninja -B build -S . \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_lib} \
  -DCMAKE_C_COMPILER=%{__cc} \
  -DCMAKE_C_FLAGS="%{optflags}" \
  -DIS_MUSL=ON \
  -DENABLE_LTO=OFF \
  -DBUILD_FLASHFETCH=OFF \
  -DBUILD_TESTS=OFF \
  -DENABLE_LUA=ON \
  -DENABLE_ZLIB=ON \
  -DENABLE_IMAGEMAGICK6=OFF \
  -DENABLE_IMAGEMAGICK7=OFF \
  -DENABLE_VULKAN=OFF \
  -DENABLE_WAYLAND=OFF \
  -DENABLE_XCB_RANDR=OFF \
  -DENABLE_XRANDR=OFF \
  -DENABLE_DRM=OFF \
  -DENABLE_VADRM=OFF \
  -DENABLE_VAX11=OFF \
  -DENABLE_VDPAU=OFF \
  -DENABLE_GIO=OFF \
  -DENABLE_DCONF=OFF \
  -DENABLE_EET=OFF \
  -DENABLE_DBUS=OFF \
  -DENABLE_EGL=OFF \
  -DENABLE_GLX=OFF \
  -DENABLE_OPENCL=OFF \
  -DENABLE_FREETYPE=OFF \
  -DENABLE_ELF=OFF \
  -DENABLE_WORDEXP=ON \
  -DENABLE_LIBZFS=OFF
cmake --build build %{?_smp_mflags}

%install
DESTDIR=%{buildroot} cmake --install build

%files
/usr/bin/fastfetch
/usr/share/bash-completion/completions/fastfetch
/usr/share/zsh/site-functions/_fastfetch
/usr/share/fish/vendor_completions.d/fastfetch.fish
/usr/share/fastfetch
/usr/share/licenses/fastfetch
/usr/share/man/man1/fastfetch.1

%changelog
