Name:           libressl
Version:        4.4.1
Release:        1
AutoReqProv:    no
Summary:        Free TLSv1.3/SSLv2.0 and cryptography library
License:        ISC AND OpenSSL
URL:            https://www.libressl.org/
Source0:        https://ftp.openbsd.org/pub/OpenBSD/LibreSSL/libressl-4.4.1.tar.gz
BuildRequires:  cc

%description
LibreSSL is a version of the TLS/crypto stack forked from OpenSSL,
providing libcrypto, libssl and libtls.

%prep
%autosetup -n libressl-4.4.1

%build
%configure --disable-static --disable-tests --with-openssldir=/etc/ssl
make %{?_smp_mflags}

%install
make install DESTDIR=%{buildroot}

%files
/usr/bin/openssl
/usr/bin/ocspcheck
/usr/lib/libcrypto.so*
/usr/lib/libssl.so*
/usr/lib/libtls.so*
/usr/lib/libcrypto.la
/usr/lib/libssl.la
/usr/lib/libtls.la
/usr/lib/pkgconfig
/usr/include/openssl
/usr/include/tls.h
/usr/share/man
/etc/ssl/cert.pem
/etc/ssl/openssl.cnf
/etc/ssl/x509v3.cnf
/etc/ssl/certs
