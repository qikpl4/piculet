Name:           libsolv
Version:        0.7.42
Release:        1
AutoReqProv:    no
Summary:        Rule-based dependency solver library
License:        BSD-3-Clause
URL:            https://github.com/openSUSE/libsolv
Source0:        https://github.com/openSUSE/libsolv/archive/refs/tags/0.7.42.tar.gz
BuildRequires:  cc cmake ninja pkgconf expat zlib zstd xz bzip2 libressl rpm

%description
libsolv is a fast and flexible dependency resolver for RPM repositories,
used by tdnf.  This build includes RPM database, RPM package, rpmmd
repository and RPM-MD XML (expat) support with zstd/xz/bzip2/zlib
compression.

%prep
%autosetup -n libsolv-0.7.42

%build
cmake -G Ninja -B build -S . \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_LIBDIR=%{_lib} \
  -DCMAKE_C_COMPILER=%{__cc} \
  -DCMAKE_C_FLAGS="%{optflags}" \
  -DENABLE_RPMDB=ON \
  -DENABLE_RPMPKG=ON \
  -DENABLE_RPMMD=ON \
  -DENABLE_COMPLEX_DEPS=ON \
  -DENABLE_ZLIB_COMPRESSION=ON \
  -DENABLE_LZMA_COMPRESSION=ON \
  -DENABLE_BZIP2_COMPRESSION=ON \
  -DENABLE_ZSTD_COMPRESSION=ON
cmake --build build --parallel %{?jobs}

%install
DESTDIR=%{buildroot} cmake --install build

%files
/usr/bin/deltainfoxml2solv
/usr/bin/dumpsolv
/usr/bin/installcheck
/usr/bin/mergesolv
/usr/bin/repo2solv
/usr/bin/repomdxml2solv
/usr/bin/rpmdb2solv
/usr/bin/rpmmd2solv
/usr/bin/rpms2solv
/usr/bin/testsolv
/usr/bin/updateinfoxml2solv
/usr/include/solv
/usr/lib/libsolv.so*
/usr/lib/libsolvext.so*
/usr/lib/pkgconfig/libsolv.pc
/usr/lib/pkgconfig/libsolvext.pc
/usr/share/cmake/Modules/FindLibSolv.cmake
/usr/share/man
