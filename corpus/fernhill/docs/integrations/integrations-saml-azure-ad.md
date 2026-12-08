---
id: integrations-saml-azure-ad
title: Set up SAML single sign-on with Azure AD
category: integrations
---
# Set up SAML single sign-on with Azure AD

You can use Azure AD (now called Microsoft Entra ID) as the identity provider for Fernhill single sign-on. SSO requires the Business or Enterprise plan, and the domain verification step is the same as for Okta.

## Create the enterprise application

1. In the Azure portal, open **Microsoft Entra ID > Enterprise applications** and click **New application**.
2. Click **Create your own application**, name it "Fernhill" and choose **Integrate any other application you don't find in the gallery**.
3. Open **Single sign-on** and choose **SAML**.
4. In **Basic SAML Configuration**, paste the Entity ID from Fernhill into **Identifier (Entity ID)** and the ACS URL into **Reply URL (Assertion Consumer Service URL)**. Leave **Sign on URL** empty.
5. In **Attributes & Claims**, set the Unique User Identifier (Name ID) to user.mail. If some users do not have a mail attribute, use user.userprincipalname instead, but only if it matches their Fernhill email.
6. Under **SAML Certificates**, copy the **App Federation Metadata Url**.

## Connect it in Fernhill

Go to **Settings > Security > Single sign-on**, choose **Azure AD**, paste the metadata URL and click **Test sign-in**. When the test works, click **Enable SSO**. Then in Azure, open **Users and groups** for the app and assign who should have access; users who are not assigned see an error from Microsoft, not from Fernhill.

## Certificate expiry

Azure signing certificates are valid for 3 years by default. Because Fernhill reads the metadata URL daily, a new certificate is picked up automatically once you make it active in Azure. If you uploaded a metadata file instead of a URL, Fernhill emails the Owner and Admins 30 days before the certificate expires, and you must upload the new file yourself. An expired or mismatched certificate causes the error "SAML response signature invalid".
