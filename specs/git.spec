Name:           git
Version:        2.56.1
Release:        1
AutoReqProv:    no
Summary:        Fast, scalable, distributed revision control system
License:        GPL-2.0-only
URL:            https://git-scm.com/
Source0:        https://www.kernel.org/pub/software/scm/git/git-2.56.1.tar.xz
BuildRequires:  cc pkgconf curl
Requires:       curl zlib libressl

%description
Git is a fast, scalable, distributed revision control system with an unusually
rich command set that provides both high-level operations and full access to
internals.

Built without Perl, Python, Tcl/Tk, gettext, iconv, expat, PCRE2 and the Rust
subsystem; HTTP(S) transport uses libcurl (LibreSSL).

%prep
%autosetup -n git-2.56.1

%build
%make_build \
  prefix=%{_prefix} \
  CFLAGS="%{optflags}" \
  NO_PERL=YesPlease NO_PYTHON=YesPlease NO_TCLTK=YesPlease NO_GETTEXT=YesPlease \
  NO_INSTALL_HARDLINKS=YesPlease NO_EXPAT=YesPlease NO_ICONV=YesPlease \
  NO_REGEX=NeedsStartEnd NO_RUST=YesPlease

%install
make \
  prefix=%{_prefix} \
  DESTDIR=%{buildroot} \
  NO_PERL=YesPlease NO_PYTHON=YesPlease NO_TCLTK=YesPlease NO_GETTEXT=YesPlease \
  NO_INSTALL_HARDLINKS=YesPlease NO_EXPAT=YesPlease NO_ICONV=YesPlease \
  NO_REGEX=NeedsStartEnd NO_RUST=YesPlease \
  install

%files
/usr/bin/git
/usr/bin/git-cvsserver
/usr/bin/git-receive-pack
/usr/bin/git-shell
/usr/bin/git-upload-archive
/usr/bin/git-upload-pack
/usr/bin/scalar
/usr/libexec/git-core
/usr/share/bash-completion/completions/git
/usr/share/git-core/templates
