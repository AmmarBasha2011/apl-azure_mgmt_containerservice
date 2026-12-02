"""مولّد تلقائياً — مكتبة azure_mgmt_containerservice لـ APL.

إدارة AKS.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure.mgmt.containerservice، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_MGMT_CONTAINERSERVICE_FUNCS = {
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_GPU_بروفيل": "azure.mgmt.containerservice.types.GPUProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_IP_تاج": "azure.mgmt.containerservice.types.IPTag",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ابسولوت_مونثلي_ستشيدول": "azure.mgmt.containerservice.types.AbsoluteMonthlySchedule",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول": "azure.mgmt.containerservice.types.AgentPool",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_احذف_ماتشينيس_باراميتير": "azure.mgmt.containerservice.types.AgentPoolDeleteMachinesParameter",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_ارتيفاكت_ستريمينج_بروفيل": "azure.mgmt.containerservice.types.AgentPoolArtifactStreamingProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_جاتيوي_بروفيل": "azure.mgmt.containerservice.types.AgentPoolGatewayProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_ستاتوس": "azure.mgmt.containerservice.types.AgentPoolStatus",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_سيكوريتي_بروفيل": "azure.mgmt.containerservice.types.AgentPoolSecurityProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_ماناجيد_كلوستير_اجينت_بول_بروفيل_بروبيرتيس": "azure.mgmt.containerservice.types.AgentPoolManagedClusterAgentPoolProfileProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_نوافذ_بروفيل": "azure.mgmt.containerservice.types.AgentPoolWindowsProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_نيتورك_بروفيل": "azure.mgmt.containerservice.types.AgentPoolNetworkProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اجينت_بول_وبجراد_سيتينجس": "azure.mgmt.containerservice.types.AgentPoolUpgradeSettings",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ادفانسيد_نيتوركينج": "azure.mgmt.containerservice.types.AdvancedNetworking",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ادفانسيد_نيتوركينج_بيرفورمانك": "azure.mgmt.containerservice.types.AdvancedNetworkingPerformance",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ادفانسيد_نيتوركينج_سيكوريتي": "azure.mgmt.containerservice.types.AdvancedNetworkingSecurity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ادفانسيد_نيتوركينج_سيكوريتي_ترانسيت_ينكريبتيون": "azure.mgmt.containerservice.types.AdvancedNetworkingSecurityTransitEncryption",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ادفانسيد_نيتوركينج_وبسيرفابيليتي": "azure.mgmt.containerservice.types.AdvancedNetworkingObservability",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ازور_مفتاح_فاولت_كمس": "azure.mgmt.containerservice.types.AzureKeyVaultKms",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_اوتو_سكال_بروفيل": "azure.mgmt.containerservice.types.AutoScaleProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بروكسي_ريساورك": "azure.mgmt.containerservice.types.ProxyResource",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بريفات_لينك_ريساورك": "azure.mgmt.containerservice.types.PrivateLinkResource",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بريفات_لينك_سيرفيك_كونيكتيون_حالة": "azure.mgmt.containerservice.types.PrivateLinkServiceConnectionState",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بريفات_يندبوينت": "azure.mgmt.containerservice.types.PrivateEndpoint",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بريفات_يندبوينت_كونيكتيون": "azure.mgmt.containerservice.types.PrivateEndpointConnection",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بريفات_يندبوينت_كونيكتيون_بروبيرتيس": "azure.mgmt.containerservice.types.PrivateEndpointConnectionProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بورت_مدى": "azure.mgmt.containerservice.types.PortRange",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_بوير_حالة": "azure.mgmt.containerservice.types.PowerState",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_تاجس_وبجيكت": "azure.mgmt.containerservice.types.TagsObject",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_تاريخ_سبان": "azure.mgmt.containerservice.types.DateSpan",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_تراكيد_ريساورك": "azure.mgmt.containerservice.types.TrackedResource",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_تروستيد_اكسيس_رول_بيندينج": "azure.mgmt.containerservice.types.TrustedAccessRoleBinding",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_تروستيد_اكسيس_رول_بيندينج_بروبيرتيس": "azure.mgmt.containerservice.types.TrustedAccessRoleBindingProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_خطأ_اديتيونال_معلومات": "azure.mgmt.containerservice.types.ErrorAdditionalInfo",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_خطأ_ديتيل": "azure.mgmt.containerservice.types.ErrorDetail",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_درانيت_بروفيل": "azure.mgmt.containerservice.types.DRANETProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ديلي_ستشيدول": "azure.mgmt.containerservice.types.DailySchedule",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ديليجاتيد_ريساورك": "azure.mgmt.containerservice.types.DelegatedResource",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ريساورك": "azure.mgmt.containerservice.types.Resource",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ريساورك_ريفيرينك": "azure.mgmt.containerservice.types.ResourceReference",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ريساورك_كوتا": "azure.mgmt.containerservice.types.ResourceQuota",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ريلاتيف_مونثلي_ستشيدول": "azure.mgmt.containerservice.types.RelativeMonthlySchedule",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ستشيدول": "azure.mgmt.containerservice.types.Schedule",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ستشيدولير_بروفيل": "azure.mgmt.containerservice.types.SchedulerProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ستشيدولير_ينستانك_بروفيل": "azure.mgmt.containerservice.types.SchedulerInstanceProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_سكال_بروفيل": "azure.mgmt.containerservice.types.ScaleProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_سنابشوت": "azure.mgmt.containerservice.types.Snapshot",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_سنابشوت_بروبيرتيس": "azure.mgmt.containerservice.types.SnapshotProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_سيرفيك_ميش_بروفيل": "azure.mgmt.containerservice.types.ServiceMeshProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_سيستيم_بيانات": "azure.mgmt.containerservice.types.SystemData",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_سيسكتل_إعداد": "azure.mgmt.containerservice.types.SysctlConfig",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_شغّل_كوماند_ريكويست": "azure.mgmt.containerservice.types.RunCommandRequest",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_فيرتوال_ماتشين_نوديس": "azure.mgmt.containerservice.types.VirtualMachineNodes",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_فيرتوال_ماتشينيس_بروفيل": "azure.mgmt.containerservice.types.VirtualMachinesProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كريتيون_بيانات": "azure.mgmt.containerservice.types.CreationData",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كلوستير_وبجراد_سيتينجس": "azure.mgmt.containerservice.types.ClusterUpgradeSettings",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كوبيرنيتيس_ريساورك_وبجيكت_ينكريبتيون_بروفيل": "azure.mgmt.containerservice.types.KubernetesResourceObjectEncryptionProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كوبيليت_إعداد": "azure.mgmt.containerservice.types.KubeletConfig",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كونتينير_سيرفيك_سش_بوبليك_مفتاح": "azure.mgmt.containerservice.types.ContainerServiceSshPublicKey",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كونتينير_سيرفيك_سش_كونفيجوراتيون": "azure.mgmt.containerservice.types.ContainerServiceSshConfiguration",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كونتينير_سيرفيك_لينوكس_بروفيل": "azure.mgmt.containerservice.types.ContainerServiceLinuxProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_كونتينير_سيرفيك_نيتورك_بروفيل": "azure.mgmt.containerservice.types.ContainerServiceNetworkProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_لوكال_DNS_بروفيل": "azure.mgmt.containerservice.types.LocalDNSProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_لوكال_DNS_وفيريد": "azure.mgmt.containerservice.types.LocalDNSOverride",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_لينوكس_OS_إعداد": "azure.mgmt.containerservice.types.LinuxOSConfig",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_سيرفيك_يدينتيتي_وسير_اسيجنيد_يدينتيتيس_قيمة": "azure.mgmt.containerservice.types.ManagedServiceIdentityUserAssignedIdentitiesValue",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير": "azure.mgmt.containerservice.types.ManagedCluster",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_AAD_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAADProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_AI_تولتشين_وبيراتور_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAIToolchainOperatorProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_API_سيرفير_اكسيس_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAPIServerAccessProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_HTTP_بروكسي_إعداد": "azure.mgmt.containerservice.types.ManagedClusterHTTPProxyConfig",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_NAT_جاتيوي_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterNATGatewayProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_NAT_جاتيوي_بروفيل_اوتباوند_I_بس": "azure.mgmt.containerservice.types.ManagedClusterNATGatewayProfileOutboundIPs",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_NAT_جاتيوي_بروفيل_اوتباوند_يب_بريفيكسيس": "azure.mgmt.containerservice.types.ManagedClusterNATGatewayProfileOutboundIpPrefixes",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_OIDC_يسوير_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterOIDCIssuerProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_SKU": "azure.mgmt.containerservice.types.ManagedClusterSKU",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_اب_راوتينج_يستيو": "azure.mgmt.containerservice.types.ManagedClusterAppRoutingIstio",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_اجينت_بول_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAgentPoolProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_اجينت_بول_بروفيل_بروبيرتيس": "azure.mgmt.containerservice.types.ManagedClusterAgentPoolProfileProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ادون_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAddonProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ادون_بروفيل_يدينتيتي": "azure.mgmt.containerservice.types.ManagedClusterAddonProfileIdentity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_اب_مونيتورينج": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileAppMonitoring",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_اب_مونيتورينج_افتح_تيليميتري_لوجس_اند_تراسيس": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileAppMonitoringOpenTelemetryLogsAndTraces",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_اب_مونيتورينج_افتح_تيليميتري_ميتريكس": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileAppMonitoringOpenTelemetryMetrics",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_اب_مونيتورينج_اوتو_ينسترومينتاتيون": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileAppMonitoringAutoInstrumentation",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_كوب_حالة_ميتريكس": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileKubeStateMetrics",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_كونتينير_ينسيغتس": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileContainerInsights",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_ميتريكس": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileMetrics",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ازور_مونيتور_بروفيل_ميتريكس_كونترول_بلان": "azure.mgmt.containerservice.types.ManagedClusterAzureMonitorProfileMetricsControlPlane",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_اوتو_وبجراد_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterAutoUpgradeProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بروبيرتيس": "azure.mgmt.containerservice.types.ManagedClusterProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بروبيرتيس_اوتو_سكالير_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterPropertiesAutoScalerProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بوتستراب_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterBootstrapProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بود_يدينتيتي": "azure.mgmt.containerservice.types.ManagedClusterPodIdentity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بود_يدينتيتي_استثناء": "azure.mgmt.containerservice.types.ManagedClusterPodIdentityException",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بود_يدينتيتي_بروفيسيونينج_خطأ": "azure.mgmt.containerservice.types.ManagedClusterPodIdentityProvisioningError",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بود_يدينتيتي_بروفيسيونينج_خطأ_بودي": "azure.mgmt.containerservice.types.ManagedClusterPodIdentityProvisioningErrorBody",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بود_يدينتيتي_بروفيسيونينج_معلومات": "azure.mgmt.containerservice.types.ManagedClusterPodIdentityProvisioningInfo",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_بود_يدينتيتي_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterPodIdentityProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_حمّل_بالانسير_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterLoadBalancerProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_حمّل_بالانسير_بروفيل_اوتباوند_IP_بريفيكسيس": "azure.mgmt.containerservice.types.ManagedClusterLoadBalancerProfileOutboundIPPrefixes",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_حمّل_بالانسير_بروفيل_اوتباوند_I_بس": "azure.mgmt.containerservice.types.ManagedClusterLoadBalancerProfileOutboundIPs",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_حمّل_بالانسير_بروفيل_ماناجيد_اوتباوند_I_بس": "azure.mgmt.containerservice.types.ManagedClusterLoadBalancerProfileManagedOutboundIPs",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستاتوس": "azure.mgmt.containerservice.types.ManagedClusterStatus",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستاتيك_يجريس_جاتيوي_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterStaticEgressGatewayProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستوراج_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterStorageProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستوراج_بروفيل_بلوب_CSI_دريفير": "azure.mgmt.containerservice.types.ManagedClusterStorageProfileBlobCSIDriver",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستوراج_بروفيل_ديسك_CSI_دريفير": "azure.mgmt.containerservice.types.ManagedClusterStorageProfileDiskCSIDriver",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستوراج_بروفيل_سنابشوت_كونترولير": "azure.mgmt.containerservice.types.ManagedClusterStorageProfileSnapshotController",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ستوراج_بروفيل_ملف_CSI_دريفير": "azure.mgmt.containerservice.types.ManagedClusterStorageProfileFileCSIDriver",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيرفيك_برينسيبال_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterServicePrincipalProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل_ديفيندير": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfileDefender",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل_ديفيندير_سيكوريتي_جاتينج": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfileDefenderSecurityGating",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل_ديفيندير_سيكوريتي_جاتينج_يدينتيتي": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfileDefenderSecurityGatingIdentity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل_ديفيندير_سيكوريتي_مونيتورينج": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfileDefenderSecurityMonitoring",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل_وركلود_يدينتيتي": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfileWorkloadIdentity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_سيكوريتي_بروفيل_يماج_كلينير": "azure.mgmt.containerservice.types.ManagedClusterSecurityProfileImageCleaner",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_كوست_اناليسيس": "azure.mgmt.containerservice.types.ManagedClusterCostAnalysis",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ماناجيد_اوتباوند_IP_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterManagedOutboundIPProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ميتريكس_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterMetricsProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_نوافذ_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterWindowsProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_نود_بروفيسيونينج_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterNodeProvisioningProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_نود_ريساورك_جمّع_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterNodeResourceGroupProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_هوستيد_سيستيم_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterHostedSystemProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_وركلود_اوتو_سكالير_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterWorkloadAutoScalerProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_وركلود_اوتو_سكالير_بروفيل_فيرتيكال_بود_اوتوسكالير": "azure.mgmt.containerservice.types.ManagedClusterWorkloadAutoScalerProfileVerticalPodAutoscaler",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_وركلود_اوتو_سكالير_بروفيل_كيدا": "azure.mgmt.containerservice.types.ManagedClusterWorkloadAutoScalerProfileKeda",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ويب_اب_راوتينج_جاتيوي_API_يمبليمينتاتيونس": "azure.mgmt.containerservice.types.ManagedClusterWebAppRoutingGatewayAPIImplementations",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_يدينتيتي": "azure.mgmt.containerservice.types.ManagedClusterIdentity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ينجريس_بروفيل": "azure.mgmt.containerservice.types.ManagedClusterIngressProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ينجريس_بروفيل_جاتيوي_كونفيجوراتيون": "azure.mgmt.containerservice.types.ManagedClusterIngressProfileGatewayConfiguration",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ينجريس_بروفيل_نجينكس": "azure.mgmt.containerservice.types.ManagedClusterIngressProfileNginx",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_كلوستير_ينجريس_بروفيل_ويب_اب_راوتينج": "azure.mgmt.containerservice.types.ManagedClusterIngressProfileWebAppRouting",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ماناجيد_ناميسباك": "azure.mgmt.containerservice.types.ManagedNamespace",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_مانوال_سكال_بروفيل": "azure.mgmt.containerservice.types.ManualScaleProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_مينتينانك_كونفيجوراتيون": "azure.mgmt.containerservice.types.MaintenanceConfiguration",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_مينتينانك_كونفيجوراتيون_بروبيرتيس": "azure.mgmt.containerservice.types.MaintenanceConfigurationProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_مينتينانك_نافذة": "azure.mgmt.containerservice.types.MaintenanceWindow",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ناميسباك_بروبيرتيس": "azure.mgmt.containerservice.types.NamespaceProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_نفيديا_GPU_بروفيل": "azure.mgmt.containerservice.types.NvidiaGPUProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_نوافذ_جمسا_بروفيل": "azure.mgmt.containerservice.types.WindowsGmsaProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_نيتورك_بوليسيس": "azure.mgmt.containerservice.types.NetworkPolicies",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_وبجراد_وفيريد_سيتينجس": "azure.mgmt.containerservice.types.UpgradeOverrideSettings",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_وسير_اسيجنيد_يدينتيتي": "azure.mgmt.containerservice.types.UserAssignedIdentity",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_وقت_سبان": "azure.mgmt.containerservice.types.TimeSpan",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_وقت_ين_أسبوع": "azure.mgmt.containerservice.types.TimeInWeek",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_ويكلي_ستشيدول": "azure.mgmt.containerservice.types.WeeklySchedule",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يدينتيتي_بيندينج": "azure.mgmt.containerservice.types.IdentityBinding",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يدينتيتي_بيندينج_بروبيرتيس": "azure.mgmt.containerservice.types.IdentityBindingProperties",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يدينتيتي_بيندينج_ماناجيد_يدينتيتي_بروفيل": "azure.mgmt.containerservice.types.IdentityBindingManagedIdentityProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يدينتيتي_بيندينج_ويدك_يسوير_بروفيل": "azure.mgmt.containerservice.types.IdentityBindingOidcIssuerProfile",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يستيو_بلوجين_سيرتيفيكات_اوثوريتي": "azure.mgmt.containerservice.types.IstioPluginCertificateAuthority",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يستيو_سيرتيفيكات_اوثوريتي": "azure.mgmt.containerservice.types.IstioCertificateAuthority",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يستيو_سيرفيك_ميش": "azure.mgmt.containerservice.types.IstioServiceMesh",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يستيو_كومبونينتس": "azure.mgmt.containerservice.types.IstioComponents",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يستيو_يجريس_جاتيوي": "azure.mgmt.containerservice.types.IstioEgressGateway",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يستيو_ينجريس_جاتيوي": "azure.mgmt.containerservice.types.IstioIngressGateway",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_يكستينديد_لوكاتيون": "azure.mgmt.containerservice.types.ExtendedLocation",
}

AZURE_MGMT_CONTAINERSERVICE_CONSTS = {
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_TYPE_تشيكينج": "azure.mgmt.containerservice.TYPE_CHECKING",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_أنواع_TYPE_تشيكينج": "azure.mgmt.containerservice.types.TYPE_CHECKING",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_فيرسيون": "azure.mgmt.containerservice.VERSION",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_موديلس_TYPE_تشيكينج": "azure.mgmt.containerservice.models.TYPE_CHECKING",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.containerservice.operations.TYPE_CHECKING",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_يو_TYPE_تشيكينج": "azure.mgmt.containerservice.aio.TYPE_CHECKING",
    "أزور_أيه_كي_إس_مجمت_كونتينيرسيرفيك_يو_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.containerservice.aio.operations.TYPE_CHECKING",
}

IMPORT_MODULES = ['azure.mgmt.containerservice', 'azure.mgmt.containerservice.aio', 'azure.mgmt.containerservice.aio.operations', 'azure.mgmt.containerservice.models', 'azure.mgmt.containerservice.operations', 'azure.mgmt.containerservice.types']
IMPORT_CHECK = r"(?<![\w.])(?:azure.mgmt.containerservice)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_MGMT_CONTAINERSERVICE_HELP = [
    "# azure_mgmt_containerservice - إدارة AKS",
]

_AZURE_MGMT_CONTAINERSERVICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_mgmt_containerservice_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_MGMT_CONTAINERSERVICE_CONSTS:
        return AZURE_MGMT_CONTAINERSERVICE_CONSTS[word]
    if word in AZURE_MGMT_CONTAINERSERVICE_FUNCS:
        return AZURE_MGMT_CONTAINERSERVICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_MGMT_CONTAINERSERVICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_MGMT_CONTAINERSERVICE_TOKEN.sub(_azure_mgmt_containerservice_replace, text)
