Name:           bash
Version:        5.3
Release:        1
AutoReqProv:    no
Summary:        GNU Bourne-Again SHell
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/bash/
Source0:        https://ftp.gnu.org/gnu/bash/bash-5.3.tar.gz
BuildRequires:  cc

%description
Bash is the GNU Project's shell, the Bourne Again SHell. It is an sh-compatible
shell that incorporates useful features from the Korn shell (ksh) and the C
shell (csh).

%prep
%autosetup -n bash-5.3

%build
%configure --disable-nls --without-bash-malloc
%make_build

%install
%make_install

%files
/usr/bin/bash
/usr/bin/bashbug
/usr/include/bash
/usr/lib/bash
/usr/lib/pkgconfig/bash.pc
/usr/share/doc/bash
/usr/share/info/bash.info
/usr/share/man/man1/bash.1
/usr/share/man/man1/bashbug.1
