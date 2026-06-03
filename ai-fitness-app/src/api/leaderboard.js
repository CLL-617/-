export function getLeaderboard(period = 'week') {
  return wx.cloud.callFunction({
    name: 'leaderboard',
    data: { action: 'getRank', period }
  }).then(res => res.result)
}
