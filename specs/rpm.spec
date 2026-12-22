Name:           rpm
Version:        6.1.1
Release:        1
AutoReqProv:    no
Summary:        The RPM package manager
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://rpm.org/
Source0:        https://github.com/rpm-software-management/rpm/archive/refs/tags/rpm-6.1.1-release.tar.gz
Patch0:         rpm-6.1.1-musl-glob-brace.patch
Patch1:         rpm-6.1.1-libcxx-iterator.patch
BuildRequires:  cc cmake ninja pkgconf lua popt zlib bzip2 xz zstd libarchive file sqlite libressl
Requires:       libarchive file sqlite libressl lua popt zlib bzip2 xz zstd

%description
RPM is a powerful and mature package manager.

%prep
%setup -n rpm-rpm-6.1.1-release
%{__patch} -p1 < %{PATCH0}
%{__patch} -p1 < %{PATCH1}

%build
cmake -G Ninja -B build -S . \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_lib} \
  -DCMAKE_C_COMPILER=%{__cc} \
  -DCMAKE_CXX_COMPILER=%{__cxx} \
  -DCMAKE_C_FLAGS="%{optflags}" \
  -DCMAKE_CXX_FLAGS="%{optflags}" \
  -DWITH_SEQUOIA=OFF -DWITH_OPENSSL=ON -DWITH_DBUS=OFF -DENABLE_NLS=OFF \
  -DENABLE_OPENMP=OFF -DWITH_CAP=OFF -DWITH_ACL=OFF -DWITH_SELINUX=OFF \
  -DWITH_AUDIT=OFF -DWITH_FSVERITY=OFF -DWITH_IMAEVM=OFF -DWITH_READLINE=OFF \
  -DWITH_LIBELF=OFF -DWITH_LIBDW=OFF -DENABLE_PYTHON=OFF -DENABLE_TESTSUITE=OFF \
  -DWITH_FAPOLICYD=OFF -DWITH_BZIP2=ON -DWITH_ZSTD=ON -DWITH_LIBLZMA=ON \
  -DWITH_ICONV=OFF \
  -DLUA_LIBRARY=/usr/lib/liblua.a -DLUA_INCLUDE_DIR=/usr/include
cmake --build build -j"$(nproc)"

%install
DESTDIR=%{buildroot} cmake --install build

%files
/usr/bin/rpm
/usr/bin/rpmbuild
/usr/bin/rpm2cpio
/usr/bin/rpmdb
/usr/bin/rpmkeys
/usr/bin/rpmsign
/usr/bin/rpmspec
/usr/bin/rpmquery
/usr/bin/rpmverify
/usr/bin/gendiff
/usr/bin/rpm-setup-autosign
/usr/bin/rpm2archive
/usr/bin/rpmgraph
/usr/bin/rpmlua
/usr/bin/rpmsort
/usr/bin/rpmuncompress
/usr/lib/rpm-plugins
/usr/share/doc/rpm
/etc/rpm
/usr/lib/rpm
/usr/lib/librpm.so*
/usr/lib/librpmio.so*
/usr/lib/librpmbuild.so*
/usr/lib/librpmsign.so*
/usr/include/rpm
/usr/lib/pkgconfig/rpm.pc
/usr/lib/cmake
/usr/share/man
