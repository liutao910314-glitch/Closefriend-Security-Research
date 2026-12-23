/*
 * Closefriend-Security-Research — Defensive YARA Detection Rules
 * Author: Steven (Closefriend-Security-Research)
 * License: Non-Commercial Defensive Source-Available License (NC-DSAL 1.0)
 *          Strictly for non-commercial defensive research, education, and anti-fraud detection.
 *          Commercial use, resale, or malicious use is strictly prohibited.
 */

rule Android_Fraud_UniApp_Anlei_Sextortion_JS
{
    meta:
        description = "Detects Uni-app JavaScript bundles exhibiting Anlei-family contacts/gallery/GPS extortion harvesting patterns"
        author = "Steven (Closefriend-Security-Research)"
        date = "2026-12-23"
        license = "NC-DSAL-1.0 (Non-Commercial Defensive Use Only)"
        severity = "critical"
        reference = "Closefriend-Security-Research v1.0.0"

    strings:
        $api_register   = "/api/Anlei/register" ascii nocase
        $api_sublist    = "/api/Anlei/subList" ascii nocase
        $api_subaddr    = "/api/Anlei/subAddress" ascii nocase
        $api_uploadimg  = "/api/AnLei/uploadImg2" ascii nocase

        $contacts_api   = "plus.contacts.getAddressBook" ascii
        $mediastore_api = "android.provider.MediaStore" ascii
        $external_uri   = "EXTERNAL_CONTENT_URI" ascii
        $settings_jump  = "ACTION_APPLICATION_DETAILS_SETTINGS" ascii

        $lure_id_1      = "Filter dan blokir kerabat, teman, kolega" ascii nocase
        $lure_maint_en  = "System maintaining..." ascii
        $lure_maint_zh  = "\u7cfb\u7edf\u7ef4\u62a4\u4e2d..." ascii

    condition:
        (2 of ($api_*)) or
        (
            $contacts_api and $mediastore_api and $external_uri and
            ($settings_jump or any of ($lure_*))
        )
}

rule Android_Fraud_Closefriend_Specific_Indicators
{
    meta:
        description = "Detects specific static indicators observed in Closefriend v1.1.0 (uni.UNI528BD0E.com)"
        author = "Steven (Closefriend-Security-Research)"
        date = "2026-12-23"
        license = "NC-DSAL-1.0 (Non-Commercial Defensive Use Only)"
        severity = "critical"
        sample_sha256 = "E75464FD3F272EEEB5742CB2D15AF1E96E6E48B4D08EAB056019E936883D68AA"

    strings:
        $pkg      = "uni.UNI528BD0E.com" ascii wide
        $uni_id   = "__UNI__528BD0E" ascii wide
        $cert_cn  = "yourcomname" ascii
        $trustmgr = "Luni/UNI528BD0E/com/CustomTrustMgr;" ascii
        $appname  = "Closefriend" ascii wide

    condition:
        ($pkg and $uni_id) or
        ($trustmgr) or
        ($appname and $cert_cn and $uni_id)
}
