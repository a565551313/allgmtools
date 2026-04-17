# API Level权限分配系统重新设计

## 1. 问题分析
当前权限系统存在以下问题：
- 权限粒度不够细，无法精确控制到每一个具体功能
- 缺少对所有功能的完整覆盖
- 权限代码与实际功能对应关系不明确

## 2. 设计目标
- 精确到每一个具体功能的权限控制
- 清晰的权限类别和层级结构
- 支持批量操作和通配符
- 与现有系统无缝集成

## 3. 权限设计方案

### 3.1 权限类别与功能映射

| 类别 | 功能 | 权限代码 | 描述 |
|------|------|----------|------|
| **账号管理** | 玩家信息 | account.player_info | 查询玩家详细信息 |
| | 踢出战斗 | account.kick_battle | 将玩家从战斗中踢出 |
| | 强制下线 | account.force_logout | 强制玩家下线 |
| | 封禁账号 | account.ban | 封禁玩家账号 |
| | 解封账号 | account.unban | 解封玩家账号 |
| | 修改密码 | account.change_password | 修改玩家密码 |
| | 给予称谓 | account.give_title | 给予玩家称谓 |
| | 发送路费 | account.send_travel_fee | 发送路费给玩家 |
| | 开通管理 | account.open_management | 开通玩家管理权限 |
| | 关闭管理 | account.close_management | 关闭玩家管理权限 |

| 类别 | 功能 | 权限代码 | 描述 |
|------|------|----------|------|
| **充值管理** | 货币充值 | recharge.currency | 充值各种货币（仙玉、点卡等） |
| | GM等级充值 | recharge.gm_level | 充值GM等级 |
| | GM币充值 | recharge.gm_coin | 充值GM币 |
| | 经验充值 | recharge.experience | 充值经验 |
| | 累充充值 | recharge.cumulative | 充值累计充值 |
| | 打造熟练 | recharge.crafting_skill | 充值打造熟练度 |
| | 裁缝熟练 | recharge.tailoring_skill | 充值裁缝熟练度 |
| | 炼金熟练 | recharge.alchemy_skill | 充值炼金熟练度 |
| | 淬灵熟练 | recharge.tempering_skill | 充值淬灵熟练度 |
| | 帮贡充值 | recharge.gang_contribution | 充值帮派贡献 |
| | 门贡充值 | recharge.faction_contribution | 充值门派贡献 |
| | 活跃积分 | recharge.activity_points | 充值活跃积分 |
| | 比武积分 | recharge.combat_points | 充值比武积分 |
| | 八卦设置 | recharge.bagua | 设置玩家八卦 |

| 类别 | 功能 | 权限代码 | 描述 |
|------|------|----------|------|
| **宝宝管理** | 获取宝宝信息 | pet.get_info | 获取玩家宝宝信息 |
| | 修改宝宝属性 | pet.modify | 修改宝宝属性 |
| | 获取坐骑 | pet.get_mount | 获取玩家坐骑信息 |
| | 修改坐骑 | pet.modify_mount | 修改坐骑属性 |
| | 宝宝装备定制 | pet.custom_equip | 定制宝宝装备 |

| 类别 | 功能 | 权限代码 | 描述 |
|------|------|----------|------|
| **装备管理** | 装备定制 | equipment.custom | 定制各种装备 |
| | 灵饰定制 | equipment.ornament | 定制灵饰 |
| | 词条管理 | equipment.affix | 管理装备词条 |

### 3.2 权限数据结构
```javascript
{
  "permissions": {
    "account": [
      { "code": "account.player_info", "name": "玩家信息", "description": "查询玩家详细信息" },
      { "code": "account.kick_battle", "name": "踢出战斗", "description": "将玩家从战斗中踢出" },
      // 其他账号管理权限...
    ],
    "recharge": [
      { "code": "recharge.currency", "name": "货币充值", "description": "充值各种货币" },
      // 其他充值管理权限...
    ],
    // 其他类别权限...
  }
}
```

## 4. 实现步骤

### 4.1 后端实现
1. 更新权限定义，添加所有具体功能的权限代码
2. 修改权限检查逻辑，支持精确到功能的权限验证
3. 更新API端点，确保每个功能都进行权限检查

### 4.2 前端实现
1. 更新`level-permissions.html`中的权限列表，添加所有具体功能
2. 修改权限选择逻辑，支持更细粒度的权限控制
3. 更新`user-functions.html`，在每个功能按钮上添加权限检查

### 4.3 权限检查逻辑
```javascript
// 检查用户是否有权限执行某个功能
function checkPermission(permissionCode) {
  const userPermissions = currentUser.permissions;
  
  // 检查是否有全局权限
  if (userPermissions.includes('*')) return true;
  
  // 检查是否有类别权限
  const category = permissionCode.split('.')[0];
  if (userPermissions.includes(`${category}.*`)) return true;
  
  // 检查是否有具体功能权限
  return userPermissions.includes(permissionCode);
}
```

## 5. 预期效果
- 每个具体功能都有独立的权限控制
- 管理员可以精确配置每个等级的权限
- 用户只能看到和使用自己有权限的功能
- 支持批量授权和撤销权限

## 6. 实施计划
1. 首先更新后端权限定义和检查逻辑
2. 然后更新前端权限配置页面
3. 最后更新功能页面，添加权限检查
4. 进行测试和验证

## 7. 风险评估
- 权限代码变更可能影响现有功能
- 大量权限项可能增加管理复杂度
- 需要确保权限检查逻辑的性能

## 8. 解决方案
- 保持向后兼容，逐步迁移
- 优化权限管理界面，支持搜索和筛选
- 实现高效的权限检查算法

## 9. 后续优化
- 添加权限组功能，方便批量管理
- 支持权限继承和覆盖
- 添加操作日志，记录权限使用情况
- 实现动态权限分配，根据角色和场景自动调整