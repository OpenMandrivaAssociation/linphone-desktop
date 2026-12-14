Summary:	Voice over IP application
Name:		linphone-desktop
Version:	6.1.2
Release:	1
License:	GPLv3+
Group:		Communications
URL:		https://www.linphone.org
Source0:	https://gitlab.linphone.org/BC/public/%{name}/-/archive/%{version}/%{name}-%{version}.tar.gz
Patch0:		linphone-desktop-6.1.2-system-sdk.patch

BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	cmake(Qt6Concurrent)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6DBus)
BuildRequires:	cmake(Qt6LinguistTools)
BuildRequires:	cmake(Qt6NetworkAuth)
BuildRequires:	cmake(Qt6Qml)
BuildRequires:	cmake(Qt6Quick)
BuildRequires:	cmake(Qt6Svg)
BuildRequires:	cmake(Qt6Test)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	cmake(BCToolbox)
BuildRequires:	cmake(BelleSIP)
BuildRequires:	cmake(LibLinphone)
BuildRequires:	cmake(Lime)
BuildRequires:	cmake(LinphoneCxx)
BuildRequires:	cmake(Mediastreamer2)
BuildRequires:	cmake(Ortp)
BuildRequires:	cmake(jsoncpp)
BuildRequires:	pkgconfig(libxml-2.0)
BuildRequires:	pkgconfig(sqlite3)
BuildRequires:	pkgconfig(x11)

Requires:	qt6-qtdeclarative
Requires:	qt6-qtsvg

Provides:	linphone = %{version}-%{release}

%description
Linphone is a free VoIP and video softphone based on the SIP protocol.
This version adds the chat window, presence, and CardDAV contacts.

%files
%license LICENSE.txt
%doc README.md CHANGELOG.md
%{_bindir}/linphone
%{_datadir}/linphone/
%{_datadir}/applications/linphone.desktop
%{_iconsdir}/hicolor/scalable/apps/linphone.svg
%{_iconsdir}/hicolor/*/apps/linphone.png

%prep
%autosetup -p1

%build
# The font resource is a big rcc object. Pass 2 scans that object for
# QRC_DATA, which an LTO bitcode file does not contain.
_nolto=$(echo %{optflags} | sed 's/ -flto\>//g')
export CFLAGS="$_nolto"
export CXXFLAGS="$_nolto"
export LDFLAGS="$(echo %{build_ldflags} | sed 's/ -flto\>//g')"
%cmake \
	-DLINPHONE_QT_ONLY:BOOL=ON \
	-DLINPHONEAPP_VERSION:STRING=%{version} \
	-DLINPHONEAPP_INSTALL_PREFIX:PATH=%{_prefix} \
	-DENABLE_APP_PACKAGING:BOOL=ON \
	-DENABLE_APP_PACKAGE_ROOTCA:BOOL=OFF \
	-DENABLE_APP_PDF_VIEWER:BOOL=OFF \
	-DENABLE_APP_OAUTH2:BOOL=OFF \
	-DENABLE_LDAP:BOOL=OFF \
	-DENABLE_STRICT:BOOL=OFF \
	-DENABLE_UNIT_TESTS:BOOL=OFF \
	-DENABLE_UPDATE_CHECK:BOOL=OFF \
	-DENABLE_NON_FREE_CODECS:BOOL=OFF \
	-DENABLE_OPENH264:BOOL=OFF \
	-DENABLE_QT_KEYCHAIN:BOOL=OFF \
	-DENABLE_BUILD_VERBOSE:BOOL=OFF \
	-DENABLE_VIDEO:BOOL=ON \
	-G Ninja
%ninja_build

%install
%ninja_install -C build
