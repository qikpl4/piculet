Name:           lsof
Version:        4.99.7
Release:        1
AutoReqProv:    no
Summary:        Lists open files for running Unix processes
License:        ISC
URL:            https://github.com/lsof-org/lsof
Source0:        https://github.com/lsof-org/lsof/releases/download/4.99.7/lsof-4.99.7.tar.gz
BuildRequires:  cc pkgconf

%description
lsof is a Unix-specific diagnostic tool. Its name stands for LiSt Open Files,
and it lists information about any files that are open by processes currently
running on the system.

%prep
%autosetup -n lsof-4.99.7

%build
%configure --without-libtirpc --without-selinux
# chroot has no groff soelim: inline the .so includes ourselves (after
# configure, which creates the `version` file the man rule depends on)
awk '/^\.so \.\// { f=substr($2,3); while ((getline l < f) > 0) print l; close(f); next } { print }' Lsof.8 > lsof.man
%make_build

%install
%make_install

%files
/usr/bin/lsof
/usr/include/lsof_fields.h
/usr/include/lsof.h
/usr/lib/liblsof.a
/usr/lib/liblsof.la
/usr/lib/liblsof.so*
/usr/share/man/man8/lsof.8
