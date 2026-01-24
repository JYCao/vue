# 企业管理系统 - 总体数据流向图

## 一、系统架构概览

```mermaid
graph TB
    subgraph "页面层 Pages"
        CE[create-enterprise.vue<br/>创建企业页面]
        ED[detail/[id].vue<br/>企业详情页面]
    end

    subgraph "业务组件层 Business Components"
        EF[EnterpriseForm.vue<br/>企业表单容器]
        EDR[EditDrawer.vue<br/>编辑抽屉容器]
    end

    subgraph "表单模块层 Form Modules"
        BI[BasicInfo.vue<br/>基础信息]
        EBI[EditBasicInfo.vue<br/>编辑基础信息]
        AI[AccountInfo.vue<br/>账户信息]
        CI[ContactInfo.vue<br/>联系人信息]
        ESR[EnterpriseSupportRule.vue<br/>扶持规则]
        AP[ApprovalProcess.vue<br/>审批流程]
        API[ApprovalInfo.vue<br/>审批信息]
    end

    subgraph "公共组件层 Common Components"
        AAC[AppAutocomplete<br/>远程搜索]
        ATF[AppTextField<br/>文本输入]
        ADP[AppDateTimePicker<br/>日期选择]
        AS[AppSelect<br/>下拉选择]
        CMA[CMemberAdvanced<br/>人员选择]
        CMP[CMonthPicker<br/>月份选择]
        CUC[CUploadCard<br/>文件上传]
        CRG[CRadioGroup<br/>单选组]
        ATA[AppTextarea<br/>文本域]
        CAW[CApprovalWorkflow<br/>审批流程展示]
        CD[ConfirmDialog<br/>确认弹窗]
        CDR[CDrawer<br/>抽屉容器]
    end

    subgraph "API层 API Services"
        SEARCH[searchEnterpriseApi<br/>企业搜索]
        DEAL[getDealInfoApi<br/>成交信息]
        CREATE[createEnterpriseApi<br/>创建企业]
        DETAIL[getEnterpriseDetailApi<br/>获取详情]
        UPDATE_BASIC[updateEnterpriseBasicInfoApi<br/>更新基础信息]
        UPDATE_ACCOUNT[updateEnterpriseAccountInfoApi<br/>更新账户信息]
        UPDATE_CONTACT[updateEnterpriseContactInfoApi<br/>更新联系人]
        CHECK[checkEnterpriseDuplicateApi<br/>重复检查]
    end

    CE --> EF
    ED --> EDR

    EF --> BI
    EF --> AI
    EF --> CI
    EF --> ESR
    EF --> AP

    EDR --> EBI
    EDR --> AI
    EDR --> CI
    EDR --> API

    BI --> AAC
    BI --> ATF
    BI --> ADP
    BI --> AS
    BI --> CMA

    ESR --> CMP
    ESR --> CRG
    ESR --> ATF

    AI --> ATF
    AI --> CUC

    CI --> ATF

    AP --> CAW
    API --> CAW

    EF --> CD
    EDR --> CDR

    AAC --> SEARCH
    BI --> DEAL
    EF --> CHECK
    EF --> CREATE
    ED --> DETAIL
    EDR --> UPDATE_BASIC
    EDR --> UPDATE_ACCOUNT
    EDR --> UPDATE_CONTACT
```

---

## 二、创建企业 - 完整数据流

```mermaid
flowchart TB
    subgraph "用户交互层"
        U1[用户访问创建页面]
        U2[用户输入企业名称]
        U3[用户输入成交ID]
        U4[用户填写表单]
        U5[用户点击提交]
        U6[用户确认提交]
        U7[用户尝试离开]
    end

    subgraph "create-enterprise.vue"
        CE_INIT[页面初始化<br/>formData响应式对象]
        CE_SUBMIT[handleSubmit]
        CE_CONFIRM[confirmSubmit]
        CE_GUARD[useFormGuard<br/>isDirty检测]
    end

    subgraph "EnterpriseForm.vue"
        EF_DATA[formData v-model双向绑定]
        EF_VALIDATE[submit - 验证所有子表单]
        EF_EMIT[emit submit事件]
    end

    subgraph "BasicInfo.vue"
        BI_DATA[formData.basicInfo]
        BI_SEARCH[企业名称搜索<br/>防抖 + AbortController]
        BI_DEAL[成交ID关联查询]
        BI_FILL[自动填充企业信息]
        BI_VALIDATE[validate]
    end

    subgraph "其他子表单"
        ESR_DATA[formData.supportRules<br/>EnterpriseSupportRule]
        AI_DATA[formData.accountInfo<br/>AccountInfo]
        CI_DATA[formData.contactInfo<br/>ContactInfo]
        AP_DATA[formData.approvalProcess<br/>ApprovalProcess]
        AI_VALIDATE[AccountInfo.validate]
        CI_VALIDATE[ContactInfo.validate]
    end

    subgraph "API调用"
        API_SEARCH[searchEnterpriseApi]
        API_DEAL[getDealInfoApi]
        API_CHECK[checkEnterpriseDuplicateApi]
        API_CREATE[createEnterpriseApi]
    end

    subgraph "路由跳转"
        NAV_APPROVAL[审批中心列表<br/>from=approval]
        NAV_ARCHIVE[档案中心列表<br/>默认]
    end

    U1 --> CE_INIT
    CE_INIT --> EF_DATA
    EF_DATA --> BI_DATA
    EF_DATA --> ESR_DATA
    EF_DATA --> AI_DATA
    EF_DATA --> CI_DATA
    EF_DATA --> AP_DATA

    U2 --> BI_SEARCH
    BI_SEARCH -->|2字符以上| API_SEARCH
    API_SEARCH -->|返回选项| BI_FILL
    BI_FILL --> BI_DATA

    U3 --> BI_DEAL
    BI_DEAL --> API_DEAL
    API_DEAL -->|关联项目/企业/客户/园区/落户日期/负责人| BI_FILL

    U4 --> EF_DATA

    U5 --> CE_SUBMIT
    CE_SUBMIT --> EF_VALIDATE
    EF_VALIDATE --> BI_VALIDATE
    EF_VALIDATE --> AI_VALIDATE
    EF_VALIDATE --> CI_VALIDATE
    BI_VALIDATE -->|验证通过| EF_EMIT
    AI_VALIDATE -->|验证通过| EF_EMIT
    CI_VALIDATE -->|验证通过| EF_EMIT
    EF_EMIT -->|显示确认弹窗| U6

    U6 --> CE_CONFIRM
    CE_CONFIRM --> API_CHECK
    API_CHECK -->|无重复| API_CREATE
    API_CREATE -->|成功| NAV_APPROVAL
    API_CREATE -->|成功| NAV_ARCHIVE

    U7 --> CE_GUARD
    CE_GUARD -->|isDirty=true| CONFIRM_DIALOG[显示离开确认弹窗]
    CONFIRM_DIALOG -->|确认| LEAVE[允许离开]
    CONFIRM_DIALOG -->|取消| STAY[阻止离开]
```

---

## 三、企业详情编辑 - 完整数据流

```mermaid
flowchart TB
    subgraph "用户交互层"
        U1[用户访问详情页]
        U2[用户点击编辑按钮]
        U3[用户编辑表单]
        U4[用户点击提交]
    end

    subgraph "detail/[id].vue"
        ED_INIT[页面初始化<br/>获取enterpriseId]
        ED_LOAD[加载企业详情]
        ED_FILL[填充各模块数据]
        ED_OPEN[打开编辑抽屉]
        ED_HANDLE[处理提交结果]
        ED_REFRESH[刷新详情数据]
    end

    subgraph "数据状态"
        BASIC_DATA[basicInfoFormData]
        ACCOUNT_DATA[accountInfoFormData]
        CONTACT_DATA[contactInfoFormData]
        SUPPORT_DATA[supportRules / taxPeriodRatio]
    end

    subgraph "EditDrawer.vue"
        EDR_SHOW[显示对应编辑组件]
        EDR_SUBMIT[handleSubmit]
        EDR_CLOSE[关闭抽屉]
    end

    subgraph "编辑子组件"
        EBI[EditBasicInfo.vue]
        EBI_VALIDATE[EditBasicInfo.validate]
        AI[AccountInfo.vue]
        AI_VALIDATE[AccountInfo.validate]
        CI[ContactInfo.vue]
        CI_VALIDATE[ContactInfo.validate]
        API_INFO[ApprovalInfo.vue]
        API_VALIDATE[ApprovalInfo.validate]
    end

    subgraph "API调用"
        GET_DETAIL[getEnterpriseDetailApi]
        UPDATE_BASIC[updateEnterpriseBasicInfoApi]
        UPDATE_ACCOUNT[updateEnterpriseAccountInfoApi]
        UPDATE_CONTACT[updateEnterpriseContactInfoApi]
    end

    U1 --> ED_INIT
    ED_INIT --> ED_LOAD
    ED_LOAD --> GET_DETAIL
    GET_DETAIL --> ED_FILL
    ED_FILL --> BASIC_DATA
    ED_FILL --> ACCOUNT_DATA
    ED_FILL --> CONTACT_DATA
    ED_FILL --> SUPPORT_DATA

    U2 --> ED_OPEN
    ED_OPEN -->|基础信息| EBI
    ED_OPEN -->|账户信息| AI
    ED_OPEN -->|联系人信息| CI

    EDR_SHOW --> EBI
    EDR_SHOW --> AI
    EDR_SHOW --> CI
    EDR_SHOW --> API_INFO

    U3 --> EBI
    U3 --> AI
    U3 --> CI

    U4 --> EDR_SUBMIT
    EDR_SUBMIT --> API_VALIDATE
    API_VALIDATE -->|验证通过| EBI_VALIDATE
    API_VALIDATE -->|验证通过| AI_VALIDATE
    API_VALIDATE -->|验证通过| CI_VALIDATE

    EBI_VALIDATE -->|验证通过| ED_HANDLE
    AI_VALIDATE -->|验证通过| ED_HANDLE
    CI_VALIDATE -->|验证通过| ED_HANDLE

    ED_HANDLE -->|基础信息| UPDATE_BASIC
    ED_HANDLE -->|账户信息| UPDATE_ACCOUNT
    ED_HANDLE -->|联系人信息| UPDATE_CONTACT

    UPDATE_BASIC -->|成功| EDR_CLOSE
    UPDATE_ACCOUNT -->|成功| EDR_CLOSE
    UPDATE_CONTACT -->|成功| EDR_CLOSE

    EDR_CLOSE --> ED_REFRESH
    ED_REFRESH --> GET_DETAIL
```

---

## 四、表单数据结构

```mermaid
classDiagram
    class FormData {
        +basicInfo: BasicInfoData
        +supportRules: SupportRuleData[]
        +accountInfo: AccountInfoData
        +contactInfo: ContactInfoData
        +approvalProcess: ApprovalProcessData
    }

    class BasicInfoData {
        +enterpriseName: string
        +dealId: string
        +relatedProject: string
        +customer: string
        +park: string
        +settleDate: string
        +businessManager: string
        +serviceManager: string
        +industry: string
        +settlementMethod: string
        +branch: string
        +remark: string
    }

    class SupportRuleData {
        +ruleType: string
        +firstTaxMonth: string
        +periodRange: DateRange
        +crossFileDiff: boolean
        +taxPeriodRatio: TaxPeriodRatio[]
    }

    class AccountInfoData {
        +bankName: string
        +bankAccount: string
        +accountName: string
        +attachments: File[]
    }

    class ContactInfoData {
        +contactName: string
        +contactPhone: string
        +contactEmail: string
        +contactAddress: string
    }

    class ApprovalProcessData {
        +approvers: Approver[]
        +ccList: User[]
    }

    FormData *-- BasicInfoData
    FormData *-- SupportRuleData
    FormData *-- AccountInfoData
    FormData *-- ContactInfoData
    FormData *-- ApprovalProcessData
```

---

## 五、核心交互流程

### 5.1 企业名称搜索流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant BI as BasicInfo.vue
    participant AAC as AppAutocomplete
    participant API as searchEnterpriseApi

    User->>AAC: 输入企业名称
    AAC->>AAC: 检查字符数 >= 2
    AAC->>AAC: 防抖处理 (SEARCH_DEBOUNCE_TIME)
    AAC->>AAC: 取消上次请求 (AbortController)
    AAC->>API: 发起搜索请求
    API-->>AAC: 返回企业列表
    AAC-->>AAC: 更新 enterpriseNameOptions
    AAC-->>User: 显示下拉选项
    User->>AAC: 选择企业
    AAC->>BI: 触发选择事件
    BI->>BI: 自动填充企业信息
```

### 5.2 成交ID关联流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant BI as BasicInfo.vue
    participant API as getDealInfoApi

    User->>BI: 输入成交ID
    BI->>API: 查询成交信息
    API-->>BI: 返回关联数据
    Note over BI: 关联项目<br/>成交对应企业<br/>所属客户<br/>所属园区<br/>落户日期<br/>负责人信息
    BI->>BI: 自动填充到表单
```

### 5.3 表单提交流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant CE as create-enterprise.vue
    participant EF as EnterpriseForm.vue
    participant BI as BasicInfo
    participant AI as AccountInfo
    participant CI as ContactInfo
    participant CD as ConfirmDialog
    participant API as API Services

    User->>CE: 点击提交按钮
    CE->>EF: 调用 submit()
    EF->>BI: validate()
    EF->>AI: validate()
    EF->>CI: validate()
    
    alt 验证失败
        BI-->>EF: 返回错误
        EF-->>CE: 显示错误提示
    else 验证通过
        EF->>CE: emit submit事件
        CE->>CD: 显示确认弹窗
        User->>CD: 确认提交
        CD->>CE: confirmSubmit()
        CE->>API: checkEnterpriseDuplicateApi()
        
        alt 存在重复
            API-->>CE: 返回重复提示
            CE-->>User: 显示重复警告
        else 无重复
            CE->>API: createEnterpriseApi()
            API-->>CE: 创建成功
            CE->>CE: 根据来源路径跳转
        end
    end
```

### 5.4 表单离开守卫流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant Router as Vue Router
    participant Guard as useFormGuard
    participant CD as ConfirmDialog

    User->>Router: 尝试离开页面/点击取消
    Router->>Guard: beforeRouteLeave
    Guard->>Guard: 检测 isDirty
    
    alt isDirty === false
        Guard-->>Router: 允许离开
    else isDirty === true
        Guard->>CD: 显示离开确认弹窗
        
        alt 用户确认
            User->>CD: 点击确认
            CD->>Guard: handleConfirm()
            Guard-->>Router: 允许离开
        else 用户取消
            User->>CD: 点击取消
            CD->>Guard: handleCancel()
            Guard-->>Router: 阻止离开
        end
    end
```

---

## 六、组件依赖关系图

```mermaid
graph LR
    subgraph "创建企业场景"
        CE[create-enterprise.vue]
        EF[EnterpriseForm.vue]
        BI[BasicInfo.vue]
        ESR[EnterpriseSupportRule.vue]
        AI1[AccountInfo.vue]
        CI1[ContactInfo.vue]
        AP[ApprovalProcess.vue]
        
        CE --> EF
        EF --> BI
        EF --> ESR
        EF --> AI1
        EF --> CI1
        EF --> AP
    end

    subgraph "详情编辑场景"
        ED[detail/[id].vue]
        EDR[EditDrawer.vue]
        EBI[EditBasicInfo.vue]
        AI2[AccountInfo.vue]
        CI2[ContactInfo.vue]
        API[ApprovalInfo.vue]
        
        ED --> EDR
        EDR --> EBI
        EDR --> AI2
        EDR --> CI2
        EDR --> API
    end

    subgraph "公共组件"
        AAC[AppAutocomplete]
        ATF[AppTextField]
        ADP[AppDateTimePicker]
        AS[AppSelect]
        CMA[CMemberAdvanced]
        CMP[CMonthPicker]
        CUC[CUploadCard]
        CRG[CRadioGroup]
        ATA[AppTextarea]
        CAW[CApprovalWorkflow]
        CD[ConfirmDialog]
        CTF[CTableFilter]
        CDR[CDrawer]
    end

    BI --> AAC
    BI --> ATF
    BI --> ADP
    BI --> AS
    BI --> CMA
    BI --> ATA

    ESR --> CMP
    ESR --> CRG
    ESR --> ATF

    AI1 --> ATF
    AI1 --> CUC
    AI2 --> ATF
    AI2 --> CUC

    CI1 --> ATF
    CI2 --> ATF

    AP --> CAW
    API --> CAW

    EF --> CD
    EDR --> CDR
```

---

## 七、状态管理流向

```mermaid
flowchart LR
    subgraph "页面状态"
        PS1[formData]
        PS2[isDirty]
        PS3[isLoading]
        PS4[enterpriseDetail]
    end

    subgraph "表单状态"
        FS1[basicInfoFormData]
        FS2[accountInfoFormData]
        FS3[contactInfoFormData]
        FS4[supportRules]
        FS5[approvalProcess]
    end

    subgraph "UI状态"
        US1[drawerVisible]
        US2[dialogVisible]
        US3[enterpriseNameOptions]
        US4[validationErrors]
    end

    subgraph "API状态"
        AS1[searchLoading]
        AS2[submitLoading]
        AS3[abortController]
    end

    PS1 -->|v-model| FS1
    PS1 -->|v-model| FS2
    PS1 -->|v-model| FS3
    PS1 -->|v-model| FS4
    PS1 -->|v-model| FS5

    FS1 -->|变更检测| PS2
    FS2 -->|变更检测| PS2
    FS3 -->|变更检测| PS2
    FS4 -->|变更检测| PS2

    AS1 --> US3
    AS2 --> PS3
    AS3 --> AS1
```

---

## 八、完整系统流程图

```mermaid
flowchart TB
    START((开始))
    
    subgraph "入口"
        ENTRY{访问类型}
        CREATE[创建企业]
        VIEW[查看详情]
    end

    subgraph "创建企业流程"
        C_INIT[初始化表单]
        C_INPUT[用户填写表单]
        C_SEARCH[企业名称搜索]
        C_DEAL[成交ID关联]
        C_VALIDATE[表单验证]
        C_CONFIRM[提交确认]
        C_CHECK[重复检查]
        C_SUBMIT[创建企业]
        C_NAV[页面跳转]
    end

    subgraph "详情编辑流程"
        D_LOAD[加载详情]
        D_DISPLAY[展示信息]
        D_EDIT{点击编辑}
        D_DRAWER[打开抽屉]
        D_MODIFY[修改信息]
        D_VALIDATE[验证表单]
        D_UPDATE[更新信息]
        D_REFRESH[刷新详情]
    end

    subgraph "表单守卫"
        G_CHECK{检测isDirty}
        G_DIALOG[显示确认弹窗]
        G_CONFIRM{用户选择}
        G_LEAVE[允许离开]
        G_STAY[阻止离开]
    end

    END((结束))

    START --> ENTRY
    ENTRY -->|创建| CREATE
    ENTRY -->|查看| VIEW

    CREATE --> C_INIT
    C_INIT --> C_INPUT
    C_INPUT --> C_SEARCH
    C_INPUT --> C_DEAL
    C_SEARCH -->|自动填充| C_INPUT
    C_DEAL -->|自动填充| C_INPUT
    C_INPUT --> C_VALIDATE
    C_VALIDATE -->|失败| C_INPUT
    C_VALIDATE -->|成功| C_CONFIRM
    C_CONFIRM -->|取消| C_INPUT
    C_CONFIRM -->|确认| C_CHECK
    C_CHECK -->|重复| C_INPUT
    C_CHECK -->|通过| C_SUBMIT
    C_SUBMIT --> C_NAV
    C_NAV --> END

    VIEW --> D_LOAD
    D_LOAD --> D_DISPLAY
    D_DISPLAY --> D_EDIT
    D_EDIT -->|是| D_DRAWER
    D_DRAWER --> D_MODIFY
    D_MODIFY --> D_VALIDATE
    D_VALIDATE -->|失败| D_MODIFY
    D_VALIDATE -->|成功| D_UPDATE
    D_UPDATE --> D_REFRESH
    D_REFRESH --> D_DISPLAY
    D_EDIT -->|否| END

    C_INPUT -.->|尝试离开| G_CHECK
    D_MODIFY -.->|尝试离开| G_CHECK
    G_CHECK -->|isDirty=false| G_LEAVE
    G_CHECK -->|isDirty=true| G_DIALOG
    G_DIALOG --> G_CONFIRM
    G_CONFIRM -->|确认| G_LEAVE
    G_CONFIRM -->|取消| G_STAY
    G_LEAVE --> END
    G_STAY -.-> C_INPUT
    G_STAY -.-> D_MODIFY
```

---

## 九、API 调用关系图

```mermaid
graph TB
    subgraph "页面组件"
        CE[create-enterprise.vue]
        ED[detail/[id].vue]
    end

    subgraph "查询类 API"
        SEARCH[searchEnterpriseApi<br/>企业名称模糊搜索]
        DEAL[getDealInfoApi<br/>成交ID关联查询]
        DETAIL[getEnterpriseDetailApi<br/>获取企业详情]
        CHECK[checkEnterpriseDuplicateApi<br/>企业重复检查]
    end

    subgraph "创建类 API"
        CREATE[createEnterpriseApi<br/>创建企业]
    end

    subgraph "更新类 API"
        UPDATE_BASIC[updateEnterpriseBasicInfoApi<br/>更新基础信息]
        UPDATE_ACCOUNT[updateEnterpriseAccountInfoApi<br/>更新账户信息]
        UPDATE_CONTACT[updateEnterpriseContactInfoApi<br/>更新联系人信息]
    end

    CE --> SEARCH
    CE --> DEAL
    CE --> CHECK
    CE --> CREATE

    ED --> DETAIL
    ED --> UPDATE_BASIC
    ED --> UPDATE_ACCOUNT
    ED --> UPDATE_CONTACT

    SEARCH -.->|返回| CE
    DEAL -.->|返回| CE
    CHECK -.->|返回| CE
    CREATE -.->|返回| CE

    DETAIL -.->|返回| ED
    UPDATE_BASIC -.->|返回| ED
    UPDATE_ACCOUNT -.->|返回| ED
    UPDATE_CONTACT -.->|返回| ED
```

---

## 十、图例说明

| 图形 | 含义 |
|------|------|
| 矩形 | 组件/函数/状态 |
| 圆角矩形 | 页面组件 |
| 菱形 | 判断/分支 |
| 圆形 | 开始/结束 |
| 实线箭头 | 数据流向/调用关系 |
| 虚线箭头 | 返回/响应/可选路径 |
| 子图 | 组件分组/模块划分 |

---

## 十一、关键设计模式

### 11.1 双向绑定模式
- 使用 `v-model` 实现父子组件数据同步
- `formData` 从页面层逐级传递到表单模块层

### 11.2 验证链模式
- 提交时从容器组件调用各子表单的 `validate()` 方法
- 所有验证通过后才触发提交事件

### 11.3 表单守卫模式
- 使用 `useFormGuard` 组合式函数
- 通过 `isDirty` 状态检测表单变更
- 离开前显示确认弹窗防止数据丢失

### 11.4 防抖搜索模式
- 企业名称搜索使用防抖处理
- 通过 `AbortController` 取消过期请求
- 避免频繁请求和竞态条件

### 11.5 抽屉编辑模式
- 详情页使用抽屉组件进行编辑
- 编辑完成后自动刷新详情数据
- 保持用户上下文不变
