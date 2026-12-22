Name:           tdnf
Version:        3.6.7
Release:        1
AutoReqProv:    no
Summary:        Tiny Dandified YUM package manager
License:        LGPL-2.1-or-later
URL:            https://github.com/vmware/tdnf
Source0:        https://github.com/vmware/tdnf/archive/refs/tags/v3.6.7.tar.gz
Patch0:         tdnf-3.6.7-piculet.patch
Requires:       rpm libsolv expat libressl curl

%description
tdnf (Tiny Dandified YUM) is a lightweight RPM package manager built on
libsolv and librpm, using RPM-MD (createrepo) repositories.

%prep
%setup -n tdnf-3.6.7
%{__patch} -p1 < %{PATCH0}

%build
cmake -G Ninja -B build -S . \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_lib} \
  -DCMAKE_C_COMPILER=%{__cc} \
  -DCMAKE_C_FLAGS="%{optflags}"
cmake --build build --parallel %{?jobs}

%install
DESTDIR=%{buildroot} cmake --install build

%files
/usr/bin/tdnf
/usr/bin/tdnf-automatic
/usr/bin/tdnf-config
/usr/bin/jsondumptest
/usr/include/tdnf
/usr/lib/libtdnf.so*
/usr/lib/libtdnfcli.so*
/usr/lib/pkgconfig/tdnf.pc
/usr/lib/pkgconfig/tdnf-cli-libs.pc
/usr/lib/tdnf-plugins
/usr/libexec/tdnf
/usr/share/tdnf
/etc/tdnf
/etc/motdgen.d
/usr/share/bash-completion/completions/tdnf
/lib/systemd/system
