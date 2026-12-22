Name:           musl
Version:        1.2.6
Release:        1
AutoReqProv:    no
Summary:        musl C library (x86_64)
License:        MIT
URL:            https://musl.libc.org/
Source0:        https://salsa.debian.org/reiner/musl/-/archive/upstream/1.2.6/musl-upstream-1.2.6.tar.gz?ref_type=tags
BuildRequires:  cc

%description
musl is a lightweight, fast, simple and free implementation of the
standard library for Linux.  This package provides the shared and static
musl libc, the dynamic linker, CRT objects and the musl headers.

%prep
%setup -n musl-upstream-1.2.6

%build
./configure \
  --prefix=/usr \
  --syslibdir=/lib \
  --target=x86_64-linux-musl \
  --disable-wrapper \
  CC="%{__cc}" \
  AR=llvm-ar \
  RANLIB=llvm-ranlib \
  CFLAGS="-O2 -g0"
make %{?_smp_mflags}

%install
make install DESTDIR=%{buildroot}

%files
/lib/ld-musl-x86_64.so.1
/usr/lib/libc.so
/usr/lib/libc.a
/usr/lib/libcrypt.a
/usr/lib/libdl.a
/usr/lib/libm.a
/usr/lib/libpthread.a
/usr/lib/libresolv.a
/usr/lib/librt.a
/usr/lib/libutil.a
/usr/lib/libxnet.a
/usr/lib/crt1.o
/usr/lib/crti.o
/usr/lib/crtn.o
/usr/lib/Scrt1.o
/usr/lib/rcrt1.o
/usr/include/*.h
/usr/include/arpa/*.h
/usr/include/bits/*.h
/usr/include/net/*.h
/usr/include/netinet/*.h
/usr/include/netpacket/*.h
/usr/include/scsi/*.h
/usr/include/sys/*.h
