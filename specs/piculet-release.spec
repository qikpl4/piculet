Name:           piculet-release
Version:        0.1
Release:        1
AutoReqProv:    no
Summary:        Piculet Linux release file and branding
License:        BlueOak-1.0.0
URL:            https://piculet.example/
BuildRequires:  cc

%description
piculet-release provides the identification files of the Piculet Linux
distribution: /etc/os-release (and its standard symlink /usr/lib/os-release),
/etc/issue, the distro identity used by tools such as fastfetch, and the
tdnf/dnf repository configuration (/etc/yum.repos.d/piculet.repo) pointing at
the local Piculet package repository.

%build
# nothing to compile

%install
mkdir -p %{buildroot}/etc %{buildroot}/usr/lib
cat > %{buildroot}/usr/lib/os-release <<'EOF'
NAME="Piculet"
ID=piculet
ID_LIKE=lnx
VERSION_ID="0.1"
VERSION="0.1 (Piculet)"
PRETTY_NAME="Piculet Linux 0.1"
ANSI_COLOR="38;2;109;74;255"
HOME_URL="https://piculet.example/"
BUG_REPORT_URL="https://piculet.example/issues"
EOF
ln -sf ../usr/lib/os-release %{buildroot}/etc/os-release
printf 'Piculet Linux 0.1 \\n \\l\n' > %{buildroot}/etc/issue
mkdir -p %{buildroot}/etc/yum.repos.d
cat > %{buildroot}/etc/yum.repos.d/piculet.repo <<'EOF'
[piculet]
name=Piculet Linux $releasever - $basearch
baseurl=https://huggingface.co/buckets/qikp/piculet-repo-tmp/resolve/
enabled=1
gpgcheck=0
repo_gpgcheck=0
metadata_expire=never
EOF
mkdir -p %{buildroot}/etc/tdnf
cp -f %{buildroot}/etc/yum.repos.d/piculet.repo %{buildroot}/etc/tdnf/piculet.repo

%files
/etc/issue
/etc/os-release
/usr/lib/os-release
/etc/yum.repos.d/piculet.repo
/etc/tdnf/piculet.repo

%changelog
